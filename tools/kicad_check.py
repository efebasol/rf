#!/usr/bin/env python3
"""Bütün kartlarda ERC, DRC ve kütüphane yolu kontrolü yapar.

Kullanım:
    python3 tools/kicad_check.py               # bütün kartlar
    python3 tools/kicad_check.py devboard      # tek kart
    python3 tools/kicad_check.py --warnings    # uyarılarda ve istisnalarda da hata ver
    python3 tools/kicad_check.py devboard --production   # üretim öncesi: uyarılarda da hata ver,
                                                         # istisnaları gözden geçirmek için listele

Raporlar build/check/<kart>/ altına yazılır. Hata varsa çıkış kodu 1 olur,
GitHub Actions bu yüzden kırmızı çarpı gösterir.
"""

from __future__ import annotations

import argparse
import re
import subprocess
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicad_common import (  # noqa: E402
    HARDWARE_DIR,
    REPO_ROOT,
    find_boards,
    find_kicad_cli,
)

# Göreli sayılan yol başlangıçları. Bunların dışındaki her yol mutlak kabul edilir.
ALLOWED_PREFIXES = ("${KIPRJMOD}", "${KICAD")


def check_lib_paths(board_dir: Path) -> list[str]:
    """Lib tablolarında ve footprint'lerde mutlak yol var mı bakar."""
    problems: list[str] = []

    for table in ("sym-lib-table", "fp-lib-table"):
        path = board_dir / table
        if not path.exists():
            continue
        for uri in re.findall(r'\(uri\s+"?([^")]+)"?\)', path.read_text(encoding="utf-8")):
            if not uri.startswith(ALLOWED_PREFIXES):
                problems.append(f"{path.relative_to(REPO_ROOT)}: mutlak yol → {uri}")

    lib_fp = HARDWARE_DIR / "lib"
    for mod in lib_fp.glob("*.pretty/*.kicad_mod"):
        text = mod.read_text(encoding="utf-8", errors="replace")
        for model in re.findall(r'\(model\s+"?([^"\s)]+)"?', text):
            if not model.startswith(ALLOWED_PREFIXES):
                problems.append(f"{mod.relative_to(REPO_ROOT)}: mutlak 3D model yolu → {model}")

    return problems


def list_exclusions(cli: str, out: Path, sch: Path, pcb: Path) -> None:
    """KiCad'de istisna olarak işaretlenmiş ihlalleri yazar. Kontrolü düşürmez, gözden geçirilsin diye."""
    for kind, cmd, src in (("ERC", ["sch", "erc"], sch), ("DRC", ["pcb", "drc", "--schematic-parity"], pcb)):
        if not src.exists():
            continue
        report = out / f"{kind.lower()}-istisnalar.rpt"
        subprocess.run([cli, *cmd, "--severity-exclusions", "-o", str(report), str(src)],
                       check=True, stdout=subprocess.DEVNULL)
        text = report.read_text(encoding="utf-8")
        count = len(re.findall(r"\(excluded\)", text))
        print(f"{'!' if count else '✓'} {kind} istisnası: {count}" + (f", rapor: {report}" if count else ""))
        if count:
            print(text)


def main() -> int:
    parser = argparse.ArgumentParser(description="ERC / DRC / lib yolu kontrolü")
    parser.add_argument("boards", nargs="*", help="Kontrol edilecek kart adları (boşsa hepsi)")
    parser.add_argument("--warnings", action="store_true", help="Uyarıları ve istisnaları da hata say")
    parser.add_argument("--production", action="store_true",
                        help="Üretim öncesi: uyarıları hata say, istisnaları listele")
    args = parser.parse_args()

    boards = find_boards()
    if args.boards:
        boards = [b for b in boards if b.parent.name in args.boards]

    # Lib yolu kontrolü kart olmasa da çalışır
    failed = False
    lib_problems = check_lib_paths(HARDWARE_DIR / "lib")
    for b in boards:
        lib_problems += check_lib_paths(b.parent)
    from fix_3d_paths import fix_text, targets
    for f in targets():
        if f.suffix == ".kicad_pcb" and fix_text(f.read_text(encoding="utf-8")) != f.read_text(encoding="utf-8"):
            lib_problems.append(f"{f.relative_to(REPO_ROOT)}: mutlak 3D model yolu, "
                                f"'python3 tools/fix_3d_paths.py' ile düzelt")
    for stray in sorted(HARDWARE_DIR.glob("*/*.kicad_sym")):
        if stray.parent.name != "lib":
            lib_problems.append(f"{stray.relative_to(REPO_ROOT)}: kart içinde kütüphane var, "
                                f"JLCImport ayarını kontrol et, sonra 'python3 tools/lib_import.py'")
    if lib_problems:
        failed = True
        print("✗ Kütüphane sorunu (Mac ↔ Windows arasında kırılır):")
        for p in sorted(set(lib_problems)):
            print("   ", p)
    else:
        print("✓ Kütüphane yolları göreli")

    if not boards:
        print("Henüz KiCad projesi yok, ERC/DRC atlandı.")
        return 1 if failed else 0

    cli = find_kicad_cli()
    if args.warnings:
        severity = ["--severity-all"]   # hata + uyarı + istisna
    elif args.production:
        severity = ["--severity-error", "--severity-warning"]
    else:
        severity = ["--severity-error"]

    for pro in boards:
        name = pro.parent.name
        out = REPO_ROOT / "build" / "check" / name
        out.mkdir(parents=True, exist_ok=True)
        sch = pro.with_suffix(".kicad_sch")
        pcb = pro.with_suffix(".kicad_pcb")
        print(f"\n== {name} ==")

        if sch.exists():
            r = subprocess.run([cli, "sch", "erc", *severity, "--exit-code-violations",
                                "-o", str(out / "erc.rpt"), str(sch)])
            print("✓ ERC temiz" if r.returncode == 0 else f"✗ ERC hatası, rapor: {out / 'erc.rpt'}")
            failed |= r.returncode != 0
        else:
            print("- Şema yok, ERC atlandı")

        if pcb.exists():
            r = subprocess.run([cli, "pcb", "drc", *severity, "--schematic-parity",
                                "--exit-code-violations", "-o", str(out / "drc.rpt"), str(pcb)])
            print("✓ DRC temiz" if r.returncode == 0 else f"✗ DRC hatası, rapor: {out / 'drc.rpt'}")
            failed |= r.returncode != 0
        else:
            print("- PCB yok, DRC atlandı")

        if args.production:
            list_exclusions(cli, out, sch, pcb)

    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

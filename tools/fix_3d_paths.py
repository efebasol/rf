#!/usr/bin/env python3
"""Mutlak 3D model yollarını göreli yola çevirir.

JLCImport, kütüphane KiCad'in varsayılan klasöründe değilse 3D model yolunu mutlak yazar:
    /Users/efebasol/Desktop/rf/hardware/lib/rf_jlc.3dshapes/X.wrl
    C:/Users/arkadas/rf/hardware/lib/rf_jlc.3dshapes/X.wrl
Bu yol başka bilgisayarda yoktur. Script bunu şuna çevirir:
    ${KIPRJMOD}/../lib/rf_jlc.3dshapes/X.wrl

Düzelttiği dosyalar: hardware/lib/*.pretty/*.kicad_mod ve hardware/<kart>/*.kicad_pcb
pre-commit hook'u bunu her commit'te kendiliğinden çalıştırır.

Kullanım:
    python3 tools/fix_3d_paths.py           # düzelt
    python3 tools/fix_3d_paths.py --check   # sadece kontrol et, düzeltilecek varsa çıkış kodu 1
"""

from __future__ import annotations

import argparse
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicad_common import HARDWARE_DIR, REPO_ROOT  # noqa: E402

# (model "<herhangi bir yol>/hardware/lib/<geri kalan>"  →  ${KIPRJMOD}/../lib/<geri kalan>
MODEL_RE = re.compile(r'(\(model\s+)"([^"]*?[/\\]+hardware[/\\]+lib[/\\]+)([^"]+)"')


def targets() -> list[Path]:
    files = sorted(HARDWARE_DIR.glob("lib/*.pretty/*.kicad_mod"))
    files += sorted(p for p in HARDWARE_DIR.glob("*/*.kicad_pcb") if p.parent.name != "lib")
    return files


def fix_text(text: str) -> str:
    def rep(m: re.Match) -> str:
        if m.group(2).startswith("${"):
            return m.group(0)
        rest = re.sub(r"[\\/]+", "/", m.group(3))
        return f'{m.group(1)}"${{KIPRJMOD}}/../lib/{rest}"'
    return MODEL_RE.sub(rep, text)


def main() -> int:
    parser = argparse.ArgumentParser(description="Mutlak 3D model yollarını düzeltir")
    parser.add_argument("--check", action="store_true", help="Değiştirme, sadece raporla")
    args = parser.parse_args()

    changed = []
    for f in targets():
        text = f.read_text(encoding="utf-8")
        new = fix_text(text)
        if new != text:
            changed.append(f)
            if not args.check:
                f.write_text(new, encoding="utf-8")

    for f in changed:
        verb = "düzeltilmeli" if args.check else "düzeltildi"
        print(f"3D yolu {verb}: {f.relative_to(REPO_ROOT)}")
    return 1 if (args.check and changed) else 0


if __name__ == "__main__":
    sys.exit(main())

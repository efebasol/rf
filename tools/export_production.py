#!/usr/bin/env python3
"""Bir kartın üretim çıktılarını production/rev<X>/ altına üretir.

Kullanım:
    python3 tools/export_production.py devboard B
    python3 tools/export_production.py devboard B --out /tmp/cikti   # CI bunu kullanır

Üretilenler:
    gerber/            gerber + delik dosyaları (PCB'deki plot ayarlarıyla)
    <kart>-rev<X>-gerber.zip
    bom.csv            Engineering BOM, MPN sütunuyla
    positions.csv
    schematic.pdf

Gerber ayarları PCB dosyasında kayıtlı plot ayarlarından alınır. KiCad'de
File → Fabrication Outputs → Gerbers penceresinde ayarları bir kez yapıp kaydet.
"""

from __future__ import annotations

import argparse
import csv
import re
import shutil
import sys
import zipfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicad_common import HARDWARE_DIR, find_kicad_cli, run  # noqa: E402

# Üretici kodunun alan adı kaynağa göre değişiyor: elle çizilen sembolde "MPN", JLCImport'ta
# "Manufacturer Part", PCM_JLCPCB kütüphanesinde "Part". Üçü de okunur, bom.csv'de tek MPN
# sütununda birleşir. Satıcı, fiyat ve stok buraya girmez.
ALT_MPN_FIELDS = ("Manufacturer Part", "Part")
BOM_FIELDS = f"Reference,Value,Footprint,${{QUANTITY}},MPN,{','.join(ALT_MPN_FIELDS)},LCSC,${{DNP}}"
BOM_LABELS = f"Refs,Value,Footprint,Qty,MPN,{','.join(ALT_MPN_FIELDS)},LCSC,DNP"
BOM_GROUP = f"Value,Footprint,MPN,{','.join(ALT_MPN_FIELDS)}"   # MPN'i farklı olan parçalar ayrı satırda kalır


def merge_mpn(path: Path) -> list[str]:
    """MPN alanlarını tek sütunda birleştirir. MPN'i boş satırların referanslarını döndürür."""
    with path.open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    empty = []
    for row in rows:
        for field in ALT_MPN_FIELDS:
            alt = row.pop(field)
            if row["MPN"] and alt and row["MPN"] != alt:
                sys.exit(f"{row['Refs']}: MPN ({row['MPN']}) ile {field} ({alt}) farklı")
            row["MPN"] = row["MPN"] or alt
        if not row["MPN"]:
            empty.append(row["Refs"])
    fields = [f for f in BOM_LABELS.split(",") if f not in ALT_MPN_FIELDS]
    with path.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fields, quoting=csv.QUOTE_ALL, lineterminator="\n")
        w.writeheader()
        w.writerows(rows)
    return empty


def main() -> int:
    parser = argparse.ArgumentParser(description="Üretim çıktılarını üretir")
    parser.add_argument("board", help="Kart adı, ör. devboard")
    parser.add_argument("rev", help="Revizyon harfi, ör. B")
    parser.add_argument("--out", help="Çıktı klasörü (varsayılan: hardware/<kart>/production/rev<X>)")
    parser.add_argument("--force", action="store_true", help="Klasör doluysa üzerine yaz")
    args = parser.parse_args()

    rev = args.rev.upper()
    if not re.fullmatch(r"[A-Z]", rev):
        sys.exit("Revizyon tek harf olmalı (A, B, C…)")

    board_dir = HARDWARE_DIR / args.board
    pros = list(board_dir.glob("*.kicad_pro"))
    if not pros:
        sys.exit(f"{board_dir} içinde .kicad_pro yok")
    pro = pros[0]
    sch = pro.with_suffix(".kicad_sch")
    pcb = pro.with_suffix(".kicad_pcb")

    out = Path(args.out) if args.out else board_dir / "production" / f"rev{rev}"
    if out.exists() and any(out.iterdir()) and not args.force:
        sys.exit(f"{out} dolu. Bu revizyon zaten üretilmiş. Bilerek yeniden üretmek için --force ver.")
    out.mkdir(parents=True, exist_ok=True)

    cli = find_kicad_cli()
    gerber = out / "gerber"
    shutil.rmtree(gerber, ignore_errors=True)
    gerber.mkdir()

    print(f"== {args.board} rev{rev} → {out}")
    run([cli, "pcb", "export", "gerbers", "--board-plot-params", "-o", f"{gerber}/", str(pcb)])
    run([cli, "pcb", "export", "drill", "--excellon-separate-th", "--generate-map",
         "--map-format", "gerberx2", "-o", f"{gerber}/", str(pcb)])
    run([cli, "pcb", "export", "pos", "--format", "csv", "--units", "mm", "--side", "both",
         "--exclude-dnp", "-o", str(out / "positions.csv"), str(pcb)])
    run([cli, "sch", "export", "bom", "--fields", BOM_FIELDS, "--labels", BOM_LABELS,
         "--group-by", BOM_GROUP, "--exclude-dnp", "-o", str(out / "bom.csv"), str(sch)])
    no_mpn = merge_mpn(out / "bom.csv")
    run([cli, "sch", "export", "pdf", "-o", str(out / "schematic.pdf"), str(sch)])

    zip_path = out / f"{args.board}-rev{rev}-gerber.zip"
    with zipfile.ZipFile(zip_path, "w", zipfile.ZIP_DEFLATED) as z:
        for f in sorted(gerber.iterdir()):
            z.write(f, f.name)

    errata = out / "errata.md"
    if not errata.exists():
        template = (HARDWARE_DIR.parent / "tools" / "templates" / "errata.md").read_text(encoding="utf-8")
        errata.write_text(template.replace("<kart>", args.board).replace("rev<X>", f"rev{rev}"),
                          encoding="utf-8")

    if no_mpn:
        print(f"\n! MPN'i boş satırlar: {'; '.join(no_mpn)}")
    print(f"\nHazır. Sonraki adımlar:\n"
          f"  git add {out.relative_to(HARDWARE_DIR.parent)}\n"
          f"  git commit -m \"{args.board} rev{rev} üretim çıktıları\"\n"
          f"  git tag -a {args.board}-rev{rev} -m \"{args.board} rev{rev} üretime gönderildi\"\n"
          f"  git push && git push origin {args.board}-rev{rev}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

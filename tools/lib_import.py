#!/usr/bin/env python3
"""JLCImport (ya da başka bir araç) ile indirilen parçaları ortak lib'e taşır.

Sembolü hardware/lib/rf_symbols.kicad_sym içine, footprint'i rf_footprints.pretty/
içine, 3D modeli 3dmodels/ içine kopyalar. Bu sırada:
  - sembolün Footprint alanını "rf_footprints:<ad>" yapar,
  - footprint'in 3D model yolunu "${KIPRJMOD}/../lib/3dmodels/<dosya>" yapar.
Böylece parça Mac'te de Windows'ta da açılır.

Kullanım:
    python3 tools/lib_import.py --from ~/Documents/KiCad/JLCImport --list
    python3 tools/lib_import.py --from ~/Documents/KiCad/JLCImport C25804 STM32F103C8T6
    python3 tools/lib_import.py --all
    python3 tools/lib_import.py --all --move     # kaynaktan sil (sadece footprint/model dosyaları)

--from bir kez verilince tools/.lib_import_source dosyasına kaydedilir,
sonraki seferlerde tekrar yazmaya gerek kalmaz.
Parça adı, sembol adının içinde geçen herhangi bir parça olabilir (büyük/küçük harf fark etmez).
"""

from __future__ import annotations

import argparse
import os
import re
import shutil
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicad_common import (  # noqa: E402
    FP_LIB_DIR,
    FP_LIB_NAME,
    MODEL_PATH_PREFIX,
    MODELS_DIR,
    SYM_LIB_FILE,
)

SOURCE_FILE = Path(__file__).resolve().parent / ".lib_import_source"
MODEL_EXTS = {".step", ".stp", ".wrl"}


# ---------------------------------------------------------------------------
# S-expression yardımcıları (KiCad dosyalarını bozmadan parça kesip eklemek için)
# ---------------------------------------------------------------------------

def top_level_children(text: str) -> list[tuple[int, int]]:
    """Kök listenin doğrudan çocuklarının (başlangıç, bitiş) indekslerini döndürür."""
    children = []
    depth = 0
    in_str = False
    start = -1
    i = 0
    while i < len(text):
        c = text[i]
        if in_str:
            if c == "\\":
                i += 2
                continue
            if c == '"':
                in_str = False
        elif c == '"':
            in_str = True
        elif c == "(":
            depth += 1
            if depth == 2:
                start = i
        elif c == ")":
            if depth == 2:
                children.append((start, i + 1))
            depth -= 1
        i += 1
    return children


def symbol_blocks(text: str) -> dict[str, str]:
    """.kicad_sym içindeki üst düzey sembolleri {ad: metin} olarak döndürür."""
    blocks = {}
    for s, e in top_level_children(text):
        block = text[s:e]
        m = re.match(r'\(symbol\s+"((?:[^"\\]|\\.)*)"', block)
        if m:
            blocks[m.group(1)] = block
    return blocks


def symbol_parent(block: str) -> str | None:
    m = re.search(r'\(extends\s+"((?:[^"\\]|\\.)*)"\)', block)
    return m.group(1) if m else None


def symbol_footprint(block: str) -> str | None:
    m = re.search(r'\(property\s+"Footprint"\s+"((?:[^"\\]|\\.)*)"', block)
    return m.group(1) if m and m.group(1) else None


def set_symbol_footprint(block: str, fp_name: str) -> str:
    return re.sub(r'(\(property\s+"Footprint"\s+")((?:[^"\\]|\\.)*)(")',
                  lambda m: f"{m.group(1)}{FP_LIB_NAME}:{fp_name}{m.group(3)}", block, count=1)


def append_symbols(lib_file: Path, blocks: list[str]) -> None:
    text = lib_file.read_text(encoding="utf-8")
    end = text.rstrip().rfind(")")
    addition = "".join("\t" + b.strip() + "\n" for b in blocks)
    lib_file.write_text(text[:end].rstrip() + "\n" + addition + ")\n", encoding="utf-8")


def remove_symbol(lib_file: Path, name: str) -> None:
    text = lib_file.read_text(encoding="utf-8")
    for s, e in top_level_children(text):
        if re.match(rf'\(symbol\s+"{re.escape(name)}"', text[s:e]):
            text = text[:s].rstrip() + "\n" + text[e:].lstrip("\n")
            break
    lib_file.write_text(text, encoding="utf-8")


# ---------------------------------------------------------------------------
# Kaynak taraması
# ---------------------------------------------------------------------------

def find_footprint(src: Path, name: str) -> Path | None:
    hits = list(src.rglob(f"{name}.kicad_mod"))
    return hits[0] if hits else None


def find_model(src: Path, model_ref: str, fp_file: Path) -> Path | None:
    """Footprint içindeki model yolunu çözer; bulamazsa dosya adını kaynakta arar."""
    expanded = os.path.expandvars(model_ref.replace("${KIPRJMOD}", str(fp_file.parent.parent)))
    p = Path(expanded).expanduser()
    if not p.is_absolute():
        p = (fp_file.parent / p).resolve()
    if p.exists():
        return p
    base = Path(model_ref.replace("\\", "/")).name
    stem = Path(base).stem
    for f in src.rglob("*"):
        if f.suffix.lower() in MODEL_EXTS and (f.name == base or f.stem == stem):
            return f
    return None


def load_source_symbols(src: Path) -> dict[str, tuple[str, Path]]:
    found: dict[str, tuple[str, Path]] = {}
    files = [src] if src.is_file() else sorted(src.rglob("*.kicad_sym"))
    for f in files:
        for name, block in symbol_blocks(f.read_text(encoding="utf-8")).items():
            found.setdefault(name, (block, f))
    return found


# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Parçaları ortak KiCad lib'ine taşır")
    parser.add_argument("parts", nargs="*", help="Aktarılacak sembol adları ya da LCSC numaraları")
    parser.add_argument("--from", dest="src", help="JLCImport'un parçaları kaydettiği klasör")
    parser.add_argument("--all", action="store_true", help="Kaynaktaki bütün sembolleri aktar")
    parser.add_argument("--list", action="store_true", help="Kaynaktakileri listele, bir şey yapma")
    parser.add_argument("--force", action="store_true", help="Lib'de aynı adla varsa üzerine yaz")
    parser.add_argument("--move", action="store_true", help="Aktarılan footprint ve modelleri kaynaktan sil")
    args = parser.parse_args()

    if args.src:
        src = Path(args.src).expanduser().resolve()
        SOURCE_FILE.write_text(str(src), encoding="utf-8")
    elif SOURCE_FILE.exists():
        src = Path(SOURCE_FILE.read_text(encoding="utf-8").strip())
    else:
        sys.exit("Kaynak klasör yok. İlk seferde --from <JLCImport klasörü> ver.")
    if not src.exists():
        sys.exit(f"Kaynak bulunamadı: {src}")

    source = load_source_symbols(src)
    if not source:
        sys.exit(f"{src} içinde .kicad_sym bulunamadı")

    if args.list:
        print(f"Kaynak: {src}")
        for name, (block, f) in sorted(source.items()):
            print(f"  {name:40s} fp: {symbol_footprint(block) or '-'}")
        return 0

    if args.all:
        selected = list(source)
    elif args.parts:
        selected = []
        for q in args.parts:
            matches = [n for n in source if q.lower() in n.lower()]
            if not matches:
                # LCSC numarası sembol adında değil, alanlarda olabilir
                matches = [n for n, (b, _) in source.items() if q.lower() in b.lower()]
            if not matches:
                print(f"! '{q}' kaynakta yok, atlandı")
            selected += [m for m in matches if m not in selected]
    else:
        sys.exit("Parça adı ver, ya da --all / --list kullan.")

    # extends ile türetilen sembollerin atasını da al
    for name in list(selected):
        parent = symbol_parent(source[name][0])
        if parent and parent in source and parent not in selected:
            selected.insert(0, parent)

    FP_LIB_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    existing = symbol_blocks(SYM_LIB_FILE.read_text(encoding="utf-8"))

    new_blocks: list[str] = []
    moved: list[Path] = []
    report: list[str] = []

    for name in selected:
        block, sym_file = source[name]
        line = f"{name}:"

        if name in existing and not args.force:
            report.append(f"{line} lib'de zaten var, atlandı (--force ile üzerine yaz)")
            continue

        fp_ref = symbol_footprint(block)
        if fp_ref:
            fp_name = fp_ref.split(":", 1)[-1]
            fp_src = find_footprint(src, fp_name)
            fp_dst = FP_LIB_DIR / f"{fp_name}.kicad_mod"
            if fp_src:
                fp_text = fp_src.read_text(encoding="utf-8")
                model_msgs = []

                def fix_model(m: re.Match) -> str:
                    ref = m.group(2) if m.group(2) is not None else m.group(3)
                    model = find_model(src, ref, fp_src)
                    if not model:
                        model_msgs.append(f"3D model bulunamadı ({Path(ref).name})")
                        return m.group(0)
                    dst = MODELS_DIR / model.name
                    if not dst.exists() or args.force:
                        shutil.copy2(model, dst)
                        moved.append(model)
                    model_msgs.append(f"3D: {model.name}")
                    return f'{m.group(1)}"{MODEL_PATH_PREFIX}{model.name}"'

                fp_text = re.sub(r'(\(model\s+)(?:"((?:[^"\\]|\\.)*)"|([^\s)"]+))', fix_model, fp_text)

                if fp_dst.exists() and not args.force:
                    line += f" footprint {fp_name} zaten var, korundu"
                else:
                    fp_dst.write_text(fp_text, encoding="utf-8")
                    moved.append(fp_src)
                    line += f" footprint {fp_name}"
                if model_msgs:
                    line += " · " + ", ".join(model_msgs)
                block = set_symbol_footprint(block, fp_name)
            elif (FP_LIB_DIR / f"{fp_name}.kicad_mod").exists():
                block = set_symbol_footprint(block, fp_name)
                line += f" footprint {fp_name} lib'de zaten vardı"
            else:
                report.append(f"{line} ! footprint {fp_name} kaynakta bulunamadı, sembol aktarılmadı "
                              f"(PCB'de kırık footprint olurdu)")
                continue
        else:
            line += " (footprint alanı boş)"

        if name in existing:
            remove_symbol(SYM_LIB_FILE, name)
        new_blocks.append(block)
        report.append(line)

    if new_blocks:
        append_symbols(SYM_LIB_FILE, new_blocks)

    print("\n".join(report) or "Aktarılacak bir şey yok.")

    if args.move:
        for f in moved:
            try:
                f.unlink()
            except OSError as e:
                print(f"! {f} silinemedi: {e}")
        print("Not: semboller kaynak .kicad_sym dosyasından silinmedi, onu JLCImport yönetiyor.")

    if any(p.suffix.lower() in MODEL_EXTS for p in moved) and not shutil.which("git-lfs"):
        print("\n! git-lfs kurulu değil. 3D modeller LFS'e girmeli: brew install git-lfs && git lfs install")

    print(f"\n{len(new_blocks)} sembol aktarıldı → {SYM_LIB_FILE.relative_to(SYM_LIB_FILE.parents[2])}")
    return 0


if __name__ == "__main__":
    sys.exit(main())

#!/usr/bin/env python3
"""Kart klasörlerine düşen parçaları ortak lib'e taşır.

JLCImport parçayı açık olan kartın klasörüne kaydeder:
    hardware/devboard/JLCImport.kicad_sym
    hardware/devboard/JLCImport.pretty/
    hardware/devboard/JLCImport.3dshapes/

Bu script onları bulur ve ortak lib'e taşır:
    sembol     → hardware/lib/rf_symbols.kicad_sym
    footprint  → hardware/lib/rf_footprints.pretty/
    3D model   → hardware/lib/3dmodels/

Ayrıca şema ve PCB dosyalarındaki "JLCImport:..." referanslarını
"rf_symbols:..." / "rf_footprints:..." olarak düzeltir.

Kullanım (KiCad kapalıyken çalıştır):
    python3 tools/lib_import.py                 # kartlardaki bütün parçaları taşı
    python3 tools/lib_import.py --list          # ne var, sadece göster
    python3 tools/lib_import.py C435835         # sadece bu parça (LCSC no ya da sembol adı)

Başka bir kütüphaneden (ör. PCM'deki JLCPCB kütüphanesi) kopyalamak için:
    python3 tools/lib_import.py --from ~/Documents/KiCad/10.0/3rdparty STM32F103C8T6
Bu modda kaynak silinmez, sadece kopyalanır.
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
    HARDWARE_DIR,
    LIB_DIR,
    MODEL_PATH_PREFIX,
    MODELS_DIR,
    REPO_ROOT,
    SYM_LIB_FILE,
    SYM_LIB_NAME,
)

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

class Source:
    """Bir .kicad_sym dosyası ve onun footprint / model aradığı kök klasör."""

    def __init__(self, sym_file: Path, search_root: Path):
        self.sym_file = sym_file
        self.root = search_root
        self.nickname = sym_file.stem
        self.symbols = symbol_blocks(sym_file.read_text(encoding="utf-8"))

    def find_footprint(self, name: str) -> Path | None:
        hits = list(self.root.rglob(f"{name}.kicad_mod"))
        return hits[0] if hits else None

    def find_model(self, model_ref: str, fp_file: Path) -> Path | None:
        """Footprint içindeki model yolunu çözer; bulamazsa dosya adını kaynakta arar."""
        expanded = model_ref.replace("${KIPRJMOD}", str(fp_file.parent.parent))
        p = Path(os.path.expandvars(expanded)).expanduser()
        if not p.is_absolute():
            p = (fp_file.parent / p).resolve()
        if p.exists():
            return p
        base = Path(model_ref.replace("\\", "/")).name
        stem = Path(base).stem
        for f in self.root.rglob("*"):
            if f.suffix.lower() in MODEL_EXTS and (f.name == base or f.stem == stem):
                return f
        return None


def board_sources() -> list[Source]:
    """Kart klasörlerinde (lib hariç) duran .kicad_sym dosyaları."""
    out = []
    for board in sorted(p for p in HARDWARE_DIR.iterdir() if p.is_dir() and p != LIB_DIR):
        for sym in sorted(board.glob("*.kicad_sym")):
            out.append(Source(sym, board))
    return out


def external_sources(path: Path) -> list[Source]:
    files = [path] if path.is_file() else sorted(path.rglob("*.kicad_sym"))
    root = path.parent if path.is_file() else path
    return [Source(f, root) for f in files]


def rewrite_references(renames: dict[str, str]) -> list[Path]:
    """Şema ve PCB dosyalarındaki "eskiLib:Ad" referanslarını yeni lib adına çevirir."""
    changed = []
    if not renames:
        return changed
    for f in sorted(HARDWARE_DIR.glob("*/*.kicad_sch")) + sorted(HARDWARE_DIR.glob("*/*.kicad_pcb")):
        text = f.read_text(encoding="utf-8")
        new = text
        for old, rep in renames.items():
            new = new.replace(f'"{old}"', f'"{rep}"')
        if new != text:
            f.write_text(new, encoding="utf-8")
            changed.append(f)
    return changed


# ---------------------------------------------------------------------------

def main() -> int:
    parser = argparse.ArgumentParser(description="Parçaları ortak KiCad lib'ine taşır")
    parser.add_argument("parts", nargs="*", help="Sadece bu parçalar (sembol adı ya da LCSC no)")
    parser.add_argument("--from", dest="src", help="Kart klasörleri yerine başka bir kütüphaneden kopyala")
    parser.add_argument("--list", action="store_true", help="Bulunan parçaları göster, bir şey yapma")
    parser.add_argument("--force", action="store_true", help="Ortak lib'de aynı adla varsa üzerine yaz")
    args = parser.parse_args()

    external = bool(args.src)
    if external:
        src_path = Path(args.src).expanduser().resolve()
        if not src_path.exists():
            sys.exit(f"Kaynak bulunamadı: {src_path}")
        sources = external_sources(src_path)
    else:
        sources = board_sources()

    entries = [(s, n) for s in sources for n in s.symbols]
    if not entries:
        print("Kart klasörlerinde taşınacak parça yok." if not external else "Kaynakta sembol bulunamadı.")
        return 0

    if args.list:
        for s, n in entries:
            print(f"  {n:40s} fp: {symbol_footprint(s.symbols[n]) or '-':40s} "
                  f"({s.sym_file.relative_to(REPO_ROOT) if not external else s.sym_file})")
        return 0

    if args.parts:
        selected = []
        for q in args.parts:
            ql = q.lower()
            hits = [e for e in entries if ql in e[1].lower()] or \
                   [e for e in entries if ql in e[0].symbols[e[1]].lower()]
            if not hits:
                print(f"! '{q}' bulunamadı, atlandı")
            selected += [h for h in hits if h not in selected]
    elif external:
        sys.exit("--from ile kullanırken parça adı ver (kütüphanenin tamamı kopyalanmaz).")
    else:
        selected = entries

    # extends ile türetilen sembollerin atasını da al
    for s, n in list(selected):
        parent = symbol_parent(s.symbols[n])
        if parent and parent in s.symbols and (s, parent) not in selected:
            selected.insert(0, (s, parent))

    FP_LIB_DIR.mkdir(parents=True, exist_ok=True)
    MODELS_DIR.mkdir(parents=True, exist_ok=True)
    existing = symbol_blocks(SYM_LIB_FILE.read_text(encoding="utf-8"))

    new_blocks: list[str] = []
    renames: dict[str, str] = {}
    to_delete: list[Path] = []
    done_symbols: list[tuple[Source, str]] = []
    report: list[str] = []

    for s, name in selected:
        block = s.symbols[name]
        line = f"{name}:"

        if name in existing and not args.force:
            # Zaten ortak lib'de: referansları yine de düzelt, kart kopyasını temizle
            renames[f"{s.nickname}:{name}"] = f"{SYM_LIB_NAME}:{name}"
            fp_ref = symbol_footprint(block)
            if fp_ref and (FP_LIB_DIR / f"{fp_ref.split(':', 1)[-1]}.kicad_mod").exists():
                renames[fp_ref] = f"{FP_LIB_NAME}:{fp_ref.split(':', 1)[-1]}"
            done_symbols.append((s, name))
            report.append(f"{line} ortak lib'de zaten var, referanslar ona bağlandı")
            continue

        fp_ref = symbol_footprint(block)
        if not fp_ref:
            report.append(f"{line} footprint alanı boş, aktarılmadı")
            continue

        fp_name = fp_ref.split(":", 1)[-1]
        fp_dst = FP_LIB_DIR / f"{fp_name}.kicad_mod"
        fp_src = s.find_footprint(fp_name)

        if fp_src:
            fp_text = fp_src.read_text(encoding="utf-8")
            notes = []

            def fix_model(m: re.Match) -> str:
                ref = m.group(2) if m.group(2) is not None else m.group(3)
                model = s.find_model(ref, fp_src)
                if not model:
                    notes.append(f"3D model bulunamadı ({Path(ref).name})")
                    return m.group(0)
                # Aynı adlı .step / .wrl kardeşlerini de taşı
                for sib in model.parent.glob(model.stem + ".*"):
                    if sib.suffix.lower() in MODEL_EXTS:
                        dst = MODELS_DIR / sib.name
                        if not dst.exists() or args.force:
                            shutil.copy2(sib, dst)
                        to_delete.append(sib)
                notes.append(f"3D: {model.stem}")
                return f'{m.group(1)}"{MODEL_PATH_PREFIX}{model.name}"'

            fp_text = re.sub(r'(\(model\s+)(?:"((?:[^"\\]|\\.)*)"|([^\s)"]+))', fix_model, fp_text)

            if fp_dst.exists() and not args.force:
                line += f" footprint {fp_name} ortak lib'de zaten var, korundu"
            else:
                fp_dst.write_text(fp_text, encoding="utf-8")
                line += f" footprint {fp_name}"
            to_delete.append(fp_src)
            if notes:
                line += " · " + ", ".join(notes)
        elif fp_dst.exists():
            line += f" footprint {fp_name} ortak lib'de zaten vardı"
        else:
            report.append(f"{line} ! footprint {fp_name} bulunamadı, aktarılmadı (PCB'de kırık footprint olurdu)")
            continue

        block = set_symbol_footprint(block, fp_name)
        if name in existing:
            remove_symbol(SYM_LIB_FILE, name)
        new_blocks.append(block)
        renames[f"{s.nickname}:{name}"] = f"{SYM_LIB_NAME}:{name}"
        renames[fp_ref] = f"{FP_LIB_NAME}:{fp_name}"
        done_symbols.append((s, name))
        report.append(line)

    if new_blocks:
        append_symbols(SYM_LIB_FILE, new_blocks)

    changed = rewrite_references(renames)

    # Kart klasöründen taşındıysa oradaki kopyaları sil
    if not external:
        for s, name in done_symbols:
            remove_symbol(s.sym_file, name)
        for f in to_delete:
            f.unlink(missing_ok=True)
        for s in sources:
            if not symbol_blocks(s.sym_file.read_text(encoding="utf-8")):
                s.sym_file.unlink()
                for d in (s.root / f"{s.nickname}.pretty", s.root / f"{s.nickname}.3dshapes"):
                    if d.is_dir() and not any(d.iterdir()):
                        d.rmdir()
                # Kartın lib tablosundan da çıkar; yoksa KiCad "kütüphane bulunamadı" der.
                # JLCImport bir sonraki indirmede kendisi geri ekler.
                for table in ("sym-lib-table", "fp-lib-table"):
                    t = s.root / table
                    if t.exists():
                        lines = t.read_text(encoding="utf-8").splitlines(keepends=True)
                        kept = [ln for ln in lines if f'(name "{s.nickname}")' not in ln]
                        if kept != lines:
                            t.write_text("".join(kept), encoding="utf-8")

    print("\n".join(report))
    print(f"\n{len(new_blocks)} parça ortak lib'e eklendi.")
    if changed:
        print("Referansları düzeltilen dosyalar:")
        for f in changed:
            print("   ", f.relative_to(REPO_ROOT))
        print("KiCad açıksa bu dosyaları kapatıp yeniden aç.")

    if any(p.suffix.lower() in MODEL_EXTS for p in MODELS_DIR.iterdir()) and not shutil.which("git-lfs"):
        print("\n! git-lfs kurulu değil. 3D modeller LFS'e girmeli: brew install git-lfs && git lfs install")
    return 0


if __name__ == "__main__":
    sys.exit(main())

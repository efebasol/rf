#!/usr/bin/env python3
"""İki commit (ya da commit ile çalışma dizini) arasındaki KiCad farkını görsel olarak gösterir.

Kullanım:
    python3 tools/kicad_diff.py                      # son commit ↔ çalışma dizini
    python3 tools/kicad_diff.py devboard-revA         # revA ↔ çalışma dizini
    python3 tools/kicad_diff.py devboard-revA main    # revA ↔ main
    python3 tools/kicad_diff.py HEAD~3 HEAD --board devboard

Çıktı: build/diff/index.html. Tarayıcıda aç.
Her şema sayfası ve PCB katmanı için eski | yeni | fark görünümü üretir.
Farkta kırmızı = silinen, yeşil = eklenen, koyu = değişmeyen.
Değişmeyen sayfalar listede gri görünür.
"""

from __future__ import annotations

import argparse
import hashlib
import html
import io
import shutil
import subprocess
import sys
import tarfile
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from kicad_common import REPO_ROOT, find_kicad_cli  # noqa: E402

PCB_LAYERS = [
    "F.Cu", "In1.Cu", "In2.Cu", "B.Cu",
    "F.Silkscreen", "B.Silkscreen",
    "F.Mask", "B.Mask",
    "F.Fab", "B.Fab",
    "Edge.Cuts",
]

WORKTREE = "WORKTREE"


def git(*args: str) -> bytes:
    return subprocess.run(["git", *args], cwd=REPO_ROOT, check=True,
                          capture_output=True).stdout


def checkout_hardware(ref: str, dest: Path) -> Path:
    """ref'teki hardware/ klasörünü dest'e çıkarır. WORKTREE ise mevcut dosyaları kullanır."""
    if ref == WORKTREE:
        return REPO_ROOT / "hardware"
    data = git("archive", "--format=tar", ref, "hardware")
    with tarfile.open(fileobj=io.BytesIO(data)) as tar:
        tar.extractall(dest, filter="data") if sys.version_info >= (3, 12) else tar.extractall(dest)
    return dest / "hardware"


def layers_in_pcb(pcb: Path) -> set[str]:
    text = pcb.read_text(encoding="utf-8", errors="replace")
    return {layer for layer in PCB_LAYERS if f'"{layer}"' in text}


def export_board(cli: str, board_dir: Path, out: Path) -> None:
    """Bir kartın şema sayfalarını ve PCB katmanlarını SVG olarak dışa aktarır."""
    pros = list(board_dir.glob("*.kicad_pro"))
    if not pros:
        return
    pro = pros[0]
    sch = pro.with_suffix(".kicad_sch")
    pcb = pro.with_suffix(".kicad_pcb")

    if sch.exists():
        sch_out = out / "sch"
        sch_out.mkdir(parents=True, exist_ok=True)
        # Arka plan rengi olmasın: fark görünümü saydam zemin üzerinde renklendiriyor
        subprocess.run([cli, "sch", "export", "svg", "--exclude-drawing-sheet",
                        "--no-background-color", "-o", str(sch_out), str(sch)],
                       check=False, capture_output=True)

    if pcb.exists():
        pcb_out = out / "pcb"
        pcb_out.mkdir(parents=True, exist_ok=True)
        for layer in sorted(layers_in_pcb(pcb)):
            target = pcb_out / f"{layer}.svg"
            subprocess.run([cli, "pcb", "export", "svg", "--exclude-drawing-sheet",
                            "-l", f"{layer},Edge.Cuts", "-o", str(target), str(pcb)],
                           check=False, capture_output=True)


def digest(path: Path) -> str:
    return hashlib.sha1(path.read_bytes()).hexdigest() if path.exists() else ""


CSS = """
body{font-family:-apple-system,Segoe UI,sans-serif;margin:0;background:#f4f4f5;color:#18181b}
header{background:#18181b;color:#fff;padding:14px 20px}
header h1{margin:0;font-size:18px}
header p{margin:4px 0 0;color:#a1a1aa;font-size:13px}
nav{position:fixed;top:64px;left:0;bottom:0;width:240px;overflow:auto;background:#fff;
    border-right:1px solid #e4e4e7;padding:10px 0;font-size:13px}
nav a{display:block;padding:4px 16px;color:#18181b;text-decoration:none}
nav a.same{color:#a1a1aa}
nav a.changed::before{content:"● ";color:#dc2626}
nav h3{margin:12px 16px 4px;font-size:12px;text-transform:uppercase;color:#71717a}
main{margin-left:240px;padding:16px 20px}
section{background:#fff;border:1px solid #e4e4e7;border-radius:8px;margin-bottom:20px;padding:12px}
section h2{margin:0 0 8px;font-size:15px}
.tabs button{border:1px solid #d4d4d8;background:#fff;padding:4px 10px;cursor:pointer;border-radius:4px}
.tabs button.on{background:#18181b;color:#fff}
.view{position:relative;background:#fff;margin-top:8px;overflow:auto;max-height:80vh}
.view img{width:100%;display:block}
.diff{position:relative}
.diff img{position:absolute;top:0;left:0}
.diff img.a{position:relative;filter:brightness(0) invert(18%) sepia(95%) saturate(6000%) hue-rotate(355deg)}
.diff img.b{filter:brightness(0) invert(45%) sepia(90%) saturate(3000%) hue-rotate(85deg);
            mix-blend-mode:multiply}
.missing{padding:30px;text-align:center;color:#a1a1aa}
"""

JS = """
function show(id, mode){
  const s=document.getElementById(id);
  s.querySelectorAll('.view').forEach(v=>v.style.display=v.dataset.mode===mode?'block':'none');
  s.querySelectorAll('.tabs button').forEach(b=>b.classList.toggle('on',b.dataset.mode===mode));
}
"""


def img(path: Path, out_root: Path, cls: str = "") -> str:
    if not path.exists():
        return '<div class="missing">bu tarafta yok</div>'
    rel = path.relative_to(out_root).as_posix()
    return f'<img class="{cls}" src="{html.escape(rel)}" loading="lazy">'


def build_html(out_root: Path, ref_a: str, ref_b: str, items: list[tuple[str, str, Path, Path]]) -> Path:
    nav: list[str] = []
    body: list[str] = []
    changed_count = 0
    last_group = None

    for idx, (group, label, a, b) in enumerate(items):
        changed = digest(a) != digest(b)
        changed_count += changed
        sid = f"s{idx}"
        if group != last_group:
            nav.append(f"<h3>{html.escape(group)}</h3>")
            last_group = group
        nav.append(f'<a href="#{sid}" class="{"changed" if changed else "same"}">{html.escape(label)}</a>')
        if not changed:
            continue
        body.append(f"""
<section id="{sid}">
  <h2>{html.escape(group)} / {html.escape(label)}</h2>
  <div class="tabs">
    <button data-mode="diff" class="on" onclick="show('{sid}','diff')">Fark</button>
    <button data-mode="a" onclick="show('{sid}','a')">Eski ({html.escape(ref_a)})</button>
    <button data-mode="b" onclick="show('{sid}','b')">Yeni ({html.escape(ref_b)})</button>
  </div>
  <div class="view diff" data-mode="diff">{img(a, out_root, "a")}{img(b, out_root, "b")}</div>
  <div class="view" data-mode="a" style="display:none">{img(a, out_root)}</div>
  <div class="view" data-mode="b" style="display:none">{img(b, out_root)}</div>
</section>""")

    if not body:
        body.append('<section><h2>Görsel fark yok</h2><p>Seçilen iki sürüm arasında şema ve PCB aynı.</p></section>')

    page = f"""<!DOCTYPE html>
<html lang="tr"><head><meta charset="utf-8"><title>KiCad fark: {html.escape(ref_a)} → {html.escape(ref_b)}</title>
<style>{CSS}</style><script>{JS}</script></head>
<body>
<header><h1>{html.escape(ref_a)} → {html.escape(ref_b)}</h1>
<p>{changed_count} sayfa/katman değişti · kırmızı = silinen, yeşil = eklenen</p></header>
<nav>{''.join(nav)}</nav>
<main>{''.join(body)}</main>
</body></html>"""
    index = out_root / "index.html"
    index.write_text(page, encoding="utf-8")
    return index


def main() -> int:
    parser = argparse.ArgumentParser(description="İki sürüm arasındaki KiCad farkını HTML olarak üretir")
    parser.add_argument("ref_a", nargs="?", default="HEAD", help="Eski sürüm (varsayılan: HEAD)")
    parser.add_argument("ref_b", nargs="?", default=WORKTREE, help="Yeni sürüm (varsayılan: çalışma dizini)")
    parser.add_argument("--board", action="append", help="Sadece bu kart(lar)")
    parser.add_argument("-o", "--out", default=str(REPO_ROOT / "build" / "diff"), help="Çıktı klasörü")
    parser.add_argument("--open", action="store_true", help="Bitince tarayıcıda aç")
    args = parser.parse_args()

    cli = find_kicad_cli()
    out_root = Path(args.out).resolve()
    shutil.rmtree(out_root, ignore_errors=True)
    out_root.mkdir(parents=True)

    with tempfile.TemporaryDirectory() as tmp:
        tmp_path = Path(tmp)
        sides = {}
        for side, ref in (("a", args.ref_a), ("b", args.ref_b)):
            hw = checkout_hardware(ref, tmp_path / side)
            boards = sorted(p.parent for p in hw.glob("*/*.kicad_pro") if p.parent.name != "lib")
            if args.board:
                boards = [b for b in boards if b.name in args.board]
            for board in boards:
                print(f"[{ref}] {board.name} dışa aktarılıyor…", flush=True)
                export_board(cli, board, out_root / side / board.name)
            sides[side] = {b.name for b in boards}

    items: list[tuple[str, str, Path, Path]] = []
    for board in sorted(sides["a"] | sides["b"]):
        for kind, title in (("sch", "şema"), ("pcb", "PCB")):
            a_dir = out_root / "a" / board / kind
            b_dir = out_root / "b" / board / kind
            names = sorted({p.name for p in a_dir.glob("*.svg")} | {p.name for p in b_dir.glob("*.svg")})
            for n in names:
                items.append((f"{board} {title}", Path(n).stem, a_dir / n, b_dir / n))

    label_b = "çalışma dizini" if args.ref_b == WORKTREE else args.ref_b
    index = build_html(out_root, args.ref_a, label_b, items)
    print(f"\nHazır: {index}")

    if args.open:
        import webbrowser
        webbrowser.open(index.as_uri())
    return 0


if __name__ == "__main__":
    sys.exit(main())

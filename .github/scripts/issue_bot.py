"""create_issues.py, update_issues.py ve cleanup_applied.py'nin ortak kodu.

Bir girdi dosyası ancak bütün adımları uygulanıp canlı issue'da doğrulandıktan sonra
"tamam" sayılır. O zaman issue gövdesine gizli bir işaret konur ve dosya temizlik
listesine yazılır. Listeye girmeyen dosyaya cleanup_applied.py dokunmaz.
"""

import json
import os
import re
import subprocess
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
DONE_LIST = os.environ.get("DONE_LIST", "")


class InputError(Exception):
    """Dosyada elle düzeltilmesi gereken bir hata var."""


def api(path: str, method: str = "GET", data: dict | None = None):
    args = ["gh", "api", "-X", method, f"repos/{REPO}/{path}"]
    if data is not None:
        args += ["--input", "-"]
    r = subprocess.run(args, input=json.dumps(data) if data is not None else None,
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(f"{method} {path}: {(r.stderr or r.stdout).strip()}")
    return json.loads(r.stdout) if r.stdout.strip() else None


def api_all(path: str) -> list:
    """Bütün sayfaları okur."""
    sep = "&" if "?" in path else "?"
    out, page = [], 1
    while True:
        part = api(f"{path}{sep}per_page=100&page={page}") or []
        out += part
        if len(part) < 100:
            return out
        page += 1


def parse(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    parts = text.split("---", 2)
    if not text.startswith("---") or len(parts) < 3:
        raise InputError("'---' ile başlayan başlık bloğu yok")
    meta = {}
    for line in parts[1].strip().splitlines():
        line = re.split(r"\s+#\s", line, maxsplit=1)[0]  # yalnız " # açıklama" silinir, "#25" kalır
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip("\"")
    return meta, parts[2].strip()


def labels(value: str) -> list[str]:
    return [l.strip() for l in value.split(",") if l.strip()]


_known_labels = None


def check_labels(names: list[str]) -> None:
    """GitHub, olmayan etiketi kendiliğinden açar. Yazım hatası yeni etiket doğurmasın."""
    global _known_labels
    if _known_labels is None:
        _known_labels = {l["name"] for l in api_all("labels")}
    missing = [n for n in names if n not in _known_labels]
    if missing:
        raise InputError(f"böyle bir etiket yok: {', '.join(missing)}")


_milestones = None


def milestone_number(title: str) -> int:
    """Milestone'u bulur. Yoksa açmaz: eski bir başlık ikinci bir milestone doğurmasın."""
    global _milestones
    if _milestones is None:
        _milestones = {m["title"]: m["number"] for m in api_all("milestones?state=all")}
    if title not in _milestones:
        raise InputError(f"'{title}' adında bir milestone yok, önce GitHub'da açılmalı")
    return _milestones[title]


def mark_done(path: Path) -> None:
    """Dosyayı, işlenen içeriğinin özetiyle birlikte temizlik listesine yazar."""
    if not DONE_LIST:
        return
    blob = subprocess.run(["git", "hash-object", str(path)], check=True,
                          capture_output=True, text=True).stdout.strip()
    with open(DONE_LIST, "a", encoding="utf-8") as f:
        f.write(f"{blob} {path.as_posix()}\n")

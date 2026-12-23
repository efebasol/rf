"""`.github/issues/*.md` dosyalarını issue olarak açar.

Dosya biçimi:
    ---
    title: Başlık
    labels: tür: görev, alan: donanım
    number: 14        # (isteğe bağlı) issue açıldıktan sonra başlığı değişirse eklenir, tekrar açılmaz
    ---
    Gövde (markdown)
"""

import json
import os
import subprocess
import sys
from pathlib import Path

REPO = os.environ["GITHUB_REPOSITORY"]
ASSIGNEE = os.environ.get("ASSIGNEE", "")


def gh(*args: str) -> str:
    return subprocess.run(["gh", *args], check=True, capture_output=True, text=True).stdout


def parse(path: Path) -> tuple[str, list[str], str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        sys.exit(f"{path}: '---' ile başlayan başlık bloğu yok")
    _, head, body = text.split("---", 2)
    meta = {}
    for line in head.strip().splitlines():
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip("\"")
    labels = [l.strip() for l in meta.get("labels", "").split(",") if l.strip()]
    # "tür: görev" gibi etiketlerde iki nokta var; virgülle ayrıldıkları için sorun yok
    return meta["title"], labels, body.strip() + "\n", meta.get("number", "")


_all = json.loads(gh("issue", "list", "-R", REPO, "--state", "all", "--limit", "500", "--json", "title,number"))
existing = {i["title"] for i in _all}
existing_numbers = {str(i["number"]) for i in _all}

for path in sorted(Path(".github/issues").glob("*.md")):
    title, labels, body, number = parse(path)
    if title in existing or (number and number in existing_numbers):
        print(f"= zaten var: {title}")
        continue
    args = ["issue", "create", "-R", REPO, "--title", title, "--body", body]
    for label in labels:
        args += ["--label", label]
    if ASSIGNEE:
        args += ["--assignee", ASSIGNEE]
    url = gh(*args).strip()
    print(f"+ {title} → {url}")

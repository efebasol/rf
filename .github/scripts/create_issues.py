"""`.github/issues/*.md` dosyalarını issue olarak açar.

Dosya adı üç rakamla başlar, ör. `034-radyo-surucusu.md`. Numara sıralama içindir,
GitHub'ın vereceği numarayla aynı olmak zorunda değildir.

Dosya biçimi:
    ---
    title: "[M2-05] Başlık"
    labels: tür: görev, alan: donanım
    milestone: M2 — Hardware Bring-up   # (isteğe bağlı) GitHub'da var olan bir milestone
    ---
    Gövde (markdown)

Açılan issue'nun gövdesine gizli bir işaret konur, dosya yeniden çalışırsa ikinci issue
açılmaz. Başarıyla açılan dosyayı cleanup_applied.py siler. İşareti olmayan ama başlığı
aynı olan bir issue varsa durum belirsizdir: yeni issue açılmaz, dosya da silinmez.
"""

import os
import sys
from pathlib import Path

from issue_bot import api, api_all, check_labels, labels, mark_done, milestone_number, parse

ASSIGNEE = os.environ.get("ASSIGNEE", "")


def main() -> int:
    paths = sorted(Path(".github/issues").glob("[0-9]*.md"))
    if not paths:
        print("Açılacak issue yok.")
        return 0

    existing = [i for i in api_all("issues?state=all") if "pull_request" not in i]
    failed = False
    for path in paths:
        try:
            meta, body = parse(path)
            title = meta["title"]
            marker = f"<!-- rf-create: {path.name} -->"

            done = next((i for i in existing if marker in (i.get("body") or "")), None)
            if done:
                print(f"= zaten açılmış: {path.name} → #{done['number']}")
                mark_done(path)
                continue
            same = next((i for i in existing if i["title"] == title), None)
            if same:
                print(f"::warning::{path.name}: aynı başlıkta #{same['number']} var ama bu dosyadan "
                      f"açılmamış. Yeni issue açılmadı, dosya yerinde bırakıldı.")
                continue

            data = {"title": title, "body": f"{body}\n\n{marker}\n", "labels": labels(meta.get("labels", ""))}
            check_labels(data["labels"])
            if meta.get("milestone"):
                data["milestone"] = milestone_number(meta["milestone"])
            if ASSIGNEE:
                data["assignees"] = [ASSIGNEE]
            new = api("issues", "POST", data)
            existing.append(new)

            live = api(f"issues/{new['number']}")
            missing = set(data["labels"]) - {l["name"] for l in live["labels"]}
            if live["title"] != title or marker not in (live["body"] or "") or missing or \
                    ("milestone" in data and (live["milestone"] or {}).get("number") != data["milestone"]):
                raise RuntimeError(f"#{new['number']} açıldı ama alanları dosyayla aynı değil")
            print(f"+ {title} → #{new['number']}")
            mark_done(path)
        except Exception as e:  # bir dosyanın hatası öbürlerini durdurmasın
            failed = True
            print(f"::error::{path.name}: {e!r}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

"""`next` etiketini CONTRIBUTING.md'deki kurala göre tek işte tutar.

- Etiket açık olan ve açık ön koşulu (GitHub "Blocked by") bulunmayan tek issue'da durur.
- `durum: beklemede` etiketli iş atlanır, `next` ondaysa başka işe geçer.
- Etiketli iş hâlâ uygunsa yerinde kalır, elle öne alınan iş böylece korunur.
  Uygun birden çok iş etiketliyse en son etiketlenen kalır.
- Uygun etiketli iş yoksa, başlığı aşama koduyla başlayan ([M1-04] gibi) uygun işlerden
  kodu en küçük olan seçilir.
- Uygun iş kalmadıysa etiket hiçbir işe verilmez, çalışma uyarıyla biter.

DRY_RUN=1 ile yalnızca ne yapacağını yazar.
"""

import os
import re
import sys

from issue_bot import api, api_all

LABEL = "next"
HOLD = "durum: beklemede"
CODE_RE = re.compile(r"\[M(\d+)-(\d+)\]")
DRY_RUN = os.environ.get("DRY_RUN") == "1"


def code(issue: dict) -> tuple[int, int] | None:
    m = CODE_RE.match(issue["title"])
    return (int(m.group(1)), int(m.group(2))) if m else None


def on_hold(issue: dict) -> bool:
    return any(l["name"] == HOLD for l in issue["labels"])


def open_blockers(num: int) -> list[int]:
    return [b["number"] for b in api_all(f"issues/{num}/dependencies/blocked_by") if b["state"] == "open"]


def labeled_at(num: int) -> str:
    return max((e["created_at"] for e in api_all(f"issues/{num}/events")
                if e["event"] == "labeled" and e["label"]["name"] == LABEL), default="")


def choose(holders: list[dict], open_issues: list[dict]) -> dict | None:
    valid = []
    for issue in holders:
        if issue["state"] != "open":
            continue
        if on_hold(issue):
            print(f"::warning::#{issue['number']} beklemede, next verilmez")
        elif blockers := open_blockers(issue["number"]):
            print(f"::warning::#{issue['number']} açık ön koşul bekliyor: "
                  f"{', '.join(f'#{b}' for b in blockers)}")
        else:
            valid.append(issue)
    if len(valid) > 1:
        return max(valid, key=lambda i: labeled_at(i["number"]))
    if valid:
        return valid[0]
    for issue in sorted((i for i in open_issues if code(i) and not on_hold(i)), key=lambda i: (code(i), i["number"])):
        if not open_blockers(issue["number"]):
            return issue
    return None


def main() -> int:
    # Issues API'si PR'ları da döndürür
    holders = [i for i in api_all(f"issues?state=all&labels={LABEL}") if "pull_request" not in i]
    open_issues = [i for i in api_all("issues?state=open") if "pull_request" not in i]
    target = choose(holders, open_issues)

    for issue in holders:
        if target is None or issue["number"] != target["number"]:
            print(f"- #{issue['number']} {issue['title']}")
            if not DRY_RUN:
                api(f"issues/{issue['number']}/labels/{LABEL}", "DELETE")
    if target is None:
        print("::warning::Açık ön koşulu olmayan, beklemede de olmayan kodlu iş yok, next etiketi verilmedi.")
    elif any(i["number"] == target["number"] for i in holders):
        print(f"= #{target['number']} {target['title']}")
    else:
        print(f"+ #{target['number']} {target['title']}")
        if not DRY_RUN:
            api(f"issues/{target['number']}/labels", "POST", {"labels": [LABEL]})
    return 0


if __name__ == "__main__":
    sys.exit(main())

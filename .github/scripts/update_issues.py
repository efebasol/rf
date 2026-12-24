"""`.github/issue-updates/*.md` dosyalarını mevcut issue'lara uygular.

Dosya adı rakamla başlar, ör. `022-01-tek-kart.md` (issue no + sıra).

Dosya biçimi (issue dışındaki satırların hepsi isteğe bağlı):
    ---
    issue: 3
    title: "[M2-02] Yeni başlık"
    milestone: M2 — Hardware Bring-up   # GitHub'da var olan bir milestone, yenisi açılmaz
    labels_add: durum: incelenecek, öncelik: yüksek
    labels_remove: durum: engellendi
    replace_body: true          # dosyanın metni issue gövdesinin yerine geçer (yorum yazılmaz)
    check: all                  # gövdedeki bütün "- [ ]" kutularını işaretler
    check: 1,2,4                # ya da sadece bu sıradaki kutuları (1'den başlar)
    close: completed            # completed | not_planned | (yazma: açık kalır)
    reopen: true                # kapalı issue'yu yeniden açar
    ---
    Yorum olarak yazılacak metin (markdown). Boşsa yorum yazılmaz.

    ### Sonuçlar
    (isteğe bağlı) Bu başlığın altındaki metin yoruma değil issue gövdesindeki
    "Sonuçlar" bölümüne yazılır. Eski issue'lardaki "Ölçüm sonuçları" ve
    "Test çıktıları" bölümleri de aynı şekilde çalışır.

`close: completed` ile kapatılırken gövdedeki "İlgili commit'ler" bölümü, mesajında
`#<issue no>` geçen commit'lerle otomatik doldurulur.

Adımların hepsi yeniden çalıştırılabilir. Bitti işareti en son, canlı issue dosyayla
karşılaştırıldıktan sonra konur. Yarıda kalan dosya sonraki çalışmada baştan uygulanır,
yorumu ikinci kez yazılmaz. Biten dosyayı cleanup_applied.py siler.
"""

import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

from issue_bot import InputError, api, api_all, check_labels, labels, mark_done, milestone_number, parse

RESULT_HEADINGS = ("Sonuçlar", "Ölçüm sonuçları", "Test çıktıları")
COMMITS_HEADING = "İlgili commit'ler"
MARKER_RE = r"<!-- rf-(?:update|create): [^>]+ -->"
SECTION_END = r"(?=\n### |\n<!-- rf-|\Z)"


def split_results(text: str) -> tuple[str, dict]:
    """Yorumdan sonuç bölümlerini ayırır."""
    found = {}
    for h in RESULT_HEADINGS:
        m = re.search(rf"^### {re.escape(h)}\n(.*?){SECTION_END}", text, re.S | re.M)
        if m:
            found[h] = m.group(1).strip()
            text = text.replace(m.group(0), "")
    return text.strip(), found


def set_section(body: str, heading: str, content: str) -> str:
    """Gövdedeki bölümün içeriğini değiştirir, bölüm yoksa ekler."""
    pat = rf"(^### {re.escape(heading)}\n\n)(.*?){SECTION_END}"
    if re.search(pat, body, re.S | re.M):
        return re.sub(pat, lambda m: m.group(1) + content.strip() + "\n", body, count=1, flags=re.S | re.M)
    block = f"### {heading}\n\n{content}\n\n"
    for anchor in ("### Bağlı issue'lar", "<!-- rf-"):
        i = body.find(anchor)
        if i != -1:
            return body[:i] + block + body[i:]
    return body.rstrip() + "\n\n" + block


def tick(body: str, check: str) -> str:
    want = None if check == "all" else {int(x) for x in check.split(",") if x.strip()}
    out, n = [], 0
    for line in body.split("\n"):
        if re.match(r"\s*- \[[ xX]\]", line):
            n += 1
            if want is None or n in want:
                line = line.replace("- [ ]", "- [x]", 1)
        out.append(line)
    return "\n".join(out)


def related_commits(num: int) -> str:
    r = subprocess.run(["git", "log", "--format=- %h %s", "-E", f"--grep=#{num}([^0-9]|$)"],
                       capture_output=True, text=True)
    return r.stdout.strip()


def apply(path: Path) -> None:
    meta, text = parse(path)
    num = int(meta["issue"])
    marker = f"<!-- rf-update: {path.name} -->"
    comment_marker = f"<!-- rf-comment: {path.name} -->"

    issue = api(f"issues/{num}")
    old_body = (issue.get("body") or "").replace("\r\n", "\n")
    if marker in old_body:
        print(f"= #{num} zaten uygulandı: {path.name}")
        mark_done(path)
        return
    comments = api_all(f"issues/{num}/comments")
    if any(marker in (c["body"] or "") for c in comments):
        # Botun eski sürümü işareti yoruma, işlem bitmeden koyuyordu. Tamam mı bilinemez.
        print(f"::warning::{path.name}: #{num} üzerinde eski biçimde işaret var, "
              f"yeniden uygulanmadı ve dosya silinmedi. Elle kontrol et.")
        return

    # Girdi hatası varsa hiçbir şeye dokunmadan dur
    close = meta.get("close", "")
    if close not in ("", "completed", "not_planned"):
        raise InputError(f"close: '{close}' geçersiz")
    add, remove = labels(meta.get("labels_add", "")), labels(meta.get("labels_remove", ""))
    check_labels(add)
    milestone = milestone_number(meta["milestone"]) if meta.get("milestone") else None

    replace = meta.get("replace_body") == "true"
    comment, results = ("", {}) if replace else split_results(text)
    body = old_body
    if replace:
        keep = "\n".join(re.findall(MARKER_RE, old_body))  # önceki işlemlerin izi kalsın
        body = f"{text}\n\n{keep}\n" if keep else f"{text}\n"
    if meta.get("check"):
        body = tick(body, meta["check"])
    for h, t in results.items():
        body = set_section(body, h, t)
    if close == "completed" and (commits := related_commits(num)):
        body = set_section(body, COMMITS_HEADING, commits)

    want = {}
    if body != old_body:
        want["body"] = body
    if meta.get("title"):
        want["title"] = meta["title"]
    if milestone:
        want["milestone"] = milestone
    if want:
        api(f"issues/{num}", "PATCH", want)

    current = {l["name"] for l in issue["labels"]}
    if set(add) - current:
        api(f"issues/{num}/labels", "POST", {"labels": add})
    for label in remove:
        if label in current:
            api(f"issues/{num}/labels/{quote(label, safe='')}", "DELETE")

    if comment and not any(comment_marker in (c["body"] or "") for c in comments):
        api(f"issues/{num}/comments", "POST", {"body": f"{comment}\n\n{comment_marker}"})

    if close:
        api(f"issues/{num}", "PATCH", {"state": "closed", "state_reason": close})
    elif meta.get("reopen") == "true":
        api(f"issues/{num}", "PATCH", {"state": "open"})

    # Canlı durum dosyanın istediği gibi mi?
    live = api(f"issues/{num}")
    live_body = (live.get("body") or "").replace("\r\n", "\n")
    names = {l["name"] for l in live["labels"]}
    wrong = []
    if live_body.strip() != body.strip():
        wrong.append("gövde")
    if meta.get("title") and live["title"] != meta["title"]:
        wrong.append("başlık")
    if milestone and (live["milestone"] or {}).get("number") != milestone:
        wrong.append("milestone")
    if set(add) - names or set(remove) & names:
        wrong.append("etiket")
    if close and (live["state"] != "closed" or live.get("state_reason") != close):
        wrong.append("kapanış")
    if not close and meta.get("reopen") == "true" and live["state"] != "open":
        wrong.append("yeniden açma")
    if comment and not any(comment_marker in (c["body"] or "") for c in api_all(f"issues/{num}/comments")):
        wrong.append("yorum")
    if wrong:
        raise RuntimeError(f"#{num} doğrulanamadı: {', '.join(wrong)}")

    api(f"issues/{num}", "PATCH", {"body": f"{live_body.rstrip()}\n{marker}\n"
                                   if re.search(MARKER_RE + r"\s*\Z", live_body)
                                   else f"{live_body.rstrip()}\n\n{marker}\n"})
    print(f"~ #{num} güncellendi: {path.name}")
    mark_done(path)


def main() -> int:
    blocked, failed = set(), False
    for path in sorted(Path(".github/issue-updates").glob("[0-9]*.md")):
        prefix = path.name.split("-", 1)[0]
        if prefix in blocked:  # aynı issue'nun sonraki dosyası öncekinin önüne geçmesin
            print(f"- {path.name}: önceki dosya uygulanamadığı için bekliyor")
            continue
        try:
            apply(path)
        except Exception as e:  # bir issue'nun hatası öbürlerini durdurmasın
            failed = True
            blocked.add(prefix)
            print(f"::error::{path.name}: {e!r}")
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())

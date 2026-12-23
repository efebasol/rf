"""`.github/issue-updates/*.md` dosyalarını mevcut issue'lara uygular.

Her dosya bir issue'ya bir kez uygulanır: yorumun sonuna gizli bir işaret konur,
işaret zaten varsa dosya atlanır. Bu yüzden dosyaları silmeye gerek yok.

Dosya adı rakamla başlamalı, ör. `003-01-test-noktalari-tamam.md` (issue no + sıra).

Dosya biçimi:
    ---
    issue: 3
    close: completed            # completed | not_planned | (yazma: açık kalır)
    reopen: true                # kapalı issue'yu yeniden açar
    check: all                  # gövdedeki bütün "- [ ]" kutularını işaretler
    check: 1,2,4                # ya da sadece bu sıradaki kutuları (1'den başlar)
    labels_add: durum: incelenecek, öncelik: yüksek
    labels_remove: durum: engellendi
    replace_body: true          # dosyanın metni issue gövdesinin yerine geçer (yorum yazılmaz)
    title: Yeni başlık          # başlığı değiştirir
    milestone: M1 revB şema     # issue'yu bu milestone'a koyar, yoksa oluşturur
    milestone_desc: Açıklama    # milestone yeni oluşturulursa açıklaması
    ---
    Yorum olarak yazılacak metin (markdown). Boşsa yorum yazılmaz.

    ### Ölçüm sonuçları
    (isteğe bağlı) Bu başlığın altındaki metin yoruma değil issue gövdesindeki
    "Ölçüm sonuçları" bölümüne yazılır.

    ### Test çıktıları
    (isteğe bağlı) Aynı şekilde gövdedeki "Test çıktıları" bölümüne yazılır.

`close: completed` ile kapatılırken gövdedeki "İlgili commit'ler" bölümü, mesajında
`#<issue no>` geçen commit'lerle otomatik doldurulur.
"""

import json
import os
import re
import subprocess
import sys
from pathlib import Path
from urllib.parse import quote

REPO = os.environ["GITHUB_REPOSITORY"]


def api(path: str, method: str = "GET", data: dict | None = None):
    args = ["gh", "api", "-X", method, f"repos/{REPO}/{path}"]
    if data is not None:
        args += ["--input", "-"]
    r = subprocess.run(args, input=json.dumps(data) if data is not None else None,
                       check=True, capture_output=True, text=True)
    return json.loads(r.stdout) if r.stdout.strip() else None


def parse(path: Path) -> tuple[dict, str]:
    text = path.read_text(encoding="utf-8")
    if not text.startswith("---"):
        sys.exit(f"{path}: '---' ile başlayan başlık bloğu yok")
    _, head, body = text.split("---", 2)
    meta = {}
    for line in head.strip().splitlines():
        line = re.split(r"\s+#\s", line, 1)[0]  # sadece " # açıklama" biçimindeki yorumu sil, "#25" kalır
        key, _, value = line.partition(":")
        meta[key.strip()] = value.strip().strip("\"")
    return meta, body.strip()


def labels(value: str) -> list[str]:
    return [l.strip() for l in value.split(",") if l.strip()]


_milestones = None

RESULT_HEADINGS = ("Ölçüm sonuçları", "Test çıktıları")
COMMITS_HEADING = "İlgili commit'ler"
SECTION_END = r"(?=\n### |\n<!-- rf-update|\Z)"


def split_results(text: str) -> tuple[str, dict]:
    """Yorumdan '### Ölçüm sonuçları' ve '### Test çıktıları' bölümlerini ayırır."""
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
    for anchor in ("### Bağlı issue'lar", "<!-- rf-update"):
        i = body.find(anchor)
        if i != -1:
            return body[:i] + block + body[i:]
    return body.rstrip() + "\n\n" + block


def related_commits(num: int) -> str:
    r = subprocess.run(["git", "log", "--format=- %h %s", "-E", f"--grep=#{num}([^0-9]|$)"],
                       capture_output=True, text=True)
    return r.stdout.strip()


def milestone_number(title: str, desc: str) -> int:
    global _milestones
    if _milestones is None:
        _milestones = {m["title"]: m["number"] for m in api("milestones?state=all&per_page=100")}
    if title not in _milestones:
        data = {"title": title}
        if desc:
            data["description"] = desc
        _milestones[title] = api("milestones", "POST", data)["number"]
    return _milestones[title]


for path in sorted(Path(".github/issue-updates").glob("[0-9]*.md")):
    meta, comment = parse(path)
    num = int(meta["issue"])
    marker = f"<!-- rf-update: {path.name} -->"

    comments = api(f"issues/{num}/comments?per_page=100")
    issue = api(f"issues/{num}")
    if any(marker in c["body"] for c in comments) or marker in (issue.get("body") or ""):
        print(f"= #{num} zaten uygulandı: {path.name}")
        continue

    if meta.get("replace_body") == "true":
        # Önceki güncellemelerin işaretlerini koru, yoksa onlar her çalışmada yeniden uygulanır
        old_markers = re.findall(r"<!-- rf-update: [^>]+ -->", issue.get("body") or "")
        keep = "\n".join(m for m in old_markers if m != marker)
        patch = {"body": f"{comment}\n\n{keep}\n{marker}\n".replace("\n\n\n", "\n\n")}
        if meta.get("title"):
            patch["title"] = meta["title"]
        api(f"issues/{num}", "PATCH", patch)
        issue["body"] = patch["body"]
    elif meta.get("title"):
        api(f"issues/{num}", "PATCH", {"title": meta["title"]})

    if meta.get("milestone"):
        num_m = milestone_number(meta["milestone"], meta.get("milestone_desc", ""))
        api(f"issues/{num}", "PATCH", {"milestone": num_m})

    results = {}
    if meta.get("replace_body") != "true":
        comment, results = split_results(comment)
        if not comment and meta.get("close"):
            comment = "Issue kapatıldı. Sonuçlar ve ilgili commit'ler issue gövdesinde."

    if meta.get("replace_body") == "true":
        pass
    elif comment:
        api(f"issues/{num}/comments", "POST", {"body": f"{comment}\n\n{marker}"})
    else:
        # Yorum yoksa da tekrar uygulanmasın diye işareti tek başına bırakmak yerine kısa not düş
        api(f"issues/{num}/comments", "POST", {"body": f"Issue güncellendi.\n\n{marker}"})

    check = meta.get("check", "")
    if check and issue.get("body"):
        want = None if check == "all" else {int(x) for x in check.split(",") if x.strip()}
        out, n = [], 0
        for line in issue["body"].split("\n"):
            if re.match(r"\s*- \[[ xX]\]", line):
                n += 1
                if want is None or n in want:
                    line = line.replace("- [ ]", "- [x]", 1)
            out.append(line)
        api(f"issues/{num}", "PATCH", {"body": "\n".join(out)})

    add = labels(meta.get("labels_add", ""))
    if add:
        api(f"issues/{num}/labels", "POST", {"labels": add})
    for label in labels(meta.get("labels_remove", "")):
        try:
            api(f"issues/{num}/labels/{quote(label, safe='')}", "DELETE")
        except subprocess.CalledProcessError:
            print(f"  ! #{num} üzerinde '{label}' etiketi yoktu")

    if results or meta.get("close") == "completed":
        body = api(f"issues/{num}")["body"] or ""
        for h, text in results.items():
            body = set_section(body, h, text)
        if meta.get("close") == "completed":
            commits = related_commits(num)
            if commits:
                body = set_section(body, COMMITS_HEADING, commits)
        api(f"issues/{num}", "PATCH", {"body": body})

    if meta.get("close"):
        api(f"issues/{num}", "PATCH", {"state": "closed", "state_reason": meta["close"]})
    elif meta.get("reopen") == "true":
        api(f"issues/{num}", "PATCH", {"state": "open"})

    print(f"~ #{num} güncellendi: {path.name}")

"""Uygulandığı doğrulanan issue dosyalarını main'den siler.

Silinecekler DONE_LIST dosyasından okunur: her satır "<blob özeti> <yol>". Listede olmayan
(başarısız, eşleşmeyen, belirsiz) dosyaya ve README'ye dokunulmaz. Dosya, uygulandıktan sonra
main'de değiştiyse o da kalır. Git geçmişi olduğu gibi durur.

Push GITHUB_TOKEN ile yapılır. GitHub bu token'la yapılan push için workflow başlatmaz,
yani temizlik kendini yeniden tetiklemez.
"""

import os
import re
import subprocess
import sys
from pathlib import Path

ALLOWED = re.compile(r"\.github/(issues|issue-updates)/[0-9][^/]*\.md")
BOT = ("-c", "user.name=github-actions[bot]",
       "-c", "user.email=41898282+github-actions[bot]@users.noreply.github.com")


def git(*args: str, check: bool = True) -> subprocess.CompletedProcess:
    return subprocess.run(["git", *args], check=check, capture_output=True, text=True)


def main() -> int:
    done = Path(os.environ["DONE_LIST"])
    entries = [l.split(" ", 1) for l in done.read_text(encoding="utf-8").splitlines()] if done.exists() else []
    entries = [(blob, path) for blob, path in entries if ALLOWED.fullmatch(path)]
    if not entries:
        print("Temizlenecek dosya yok.")
        return 0

    for _ in range(3):  # bu sırada main ilerlediyse yeni hâlinin üstünden tekrar dene
        git("fetch", "origin", "main")
        git("checkout", "--force", "--detach", "FETCH_HEAD")
        remove = []
        for blob, path in entries:
            now = git("rev-parse", "--verify", "--quiet", f"HEAD:{path}", check=False).stdout.strip()
            if now == blob:
                remove.append(path)
            elif now:
                print(f"! {path} uygulandıktan sonra değişmiş, silinmedi")
        if not remove:
            print("Temizlenecek dosya kalmadı.")
            return 0
        git("rm", "--quiet", "--", *remove)
        git(*BOT, "commit", "-m", f"Uygulanan {len(remove)} issue dosyası temizlendi")
        push = git("push", "origin", "HEAD:main", check=False)
        if push.returncode == 0:
            print("Silindi:\n  " + "\n  ".join(remove))
            return 0
        print(push.stderr.strip())
    print("::error::Temizlik main'e gönderilemedi. Dosyalar duruyor, sonraki çalışmada yeniden denenir.")
    return 1


if __name__ == "__main__":
    sys.exit(main())

# 0007 — Paket başlığı 7 bayt: 2 baytlık sıra numarası ve sürüm alanı

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Neden:** Sıra numarası tekrar gelen komutu ayırt etmek için kullanılıyor. Bir bayt olunca 10 saniyede bir paketle 43 dakikada başa dönüyor ve yeni komut eski sanılıp atılabilir. İki baytla bu süre 7,6 gün. Sürüm alanı, sahada eski ve yeni yazılım bir arada kalınca paketlerin yanlış okunmasını önler.

**Alternatifler:** Sürüm için ayrı bir bayt. Gerek yok, uzunluk baytının üst iki biti boştaydı.

**Sonuç / bedeli:** Her paket bir bayt uzadı. SF7'de paketin boyuna göre 0 ya da 5 ms ekler. Sürüm bitlerinin yeri hiçbir sürümde değişmez. Şimdiki sürüm 1, her pakete imza (MIC) eklenince 2 olacak. Alanların tamamı [çizimin](../architecture/README.md) 7. bölümünde, M0'dan sonra `docs/architecture/protokol.md` dosyasında.

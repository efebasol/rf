# 0003 — Acil durdurma LoRa'ya bırakılmaz

**Tarih:** 19 Aralık 2026
**Durum:** kabul

**Neden:** Radyo paketi kaybolabilir, kanal dolu olabilir, pil bitebilir. İnsan güvenliği böyle bir bağlantıya bağlanamaz.

**Alternatifler:** Yok. Acil stop kablolu güvenlik hattında kalır.

**Sonuç / bedeli:** LoRa'dan giden "durdur" komutu normal çalışma durdurmasıdır. Beslemeli alıcı 60 saniye boyunca beacon duymazsa kendisi güvenli duruma geçer. Bu da acil stopun yerine geçmez.

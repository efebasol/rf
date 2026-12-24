# 0011 — Protokol önce bilgisayarda yazılır (Faz 0, M0)

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Neden:** Kart haftalar sonra gelecek, protokol kodu karta ihtiyaç duymuyor. `radio.h` arayüzünün altına sahte bir radyo konunca kayıp, gecikme ve çakışma istenen oranda üretilir. Havada bir günde görülecek hata bilgisayarda saniyeler içinde çıkar, aynı test her değişiklikte tekrar çalışır.

**Alternatifler:** Kartı beklemek ya da breadboard'da iki modülle başlamak. İkisi de yapılabilir ama kaybı istediğin oranda ayarlayamazsın.

**Sonuç / bedeli:** Protokol kodu donanımın hiçbir pinini bilmez, yalnızca `radio.h`'yi çağırır. Kart gelince altına gerçek SX1262 sürücüsü takılır. M0 işleri donanımla (M1–M3) aynı anda yürür.

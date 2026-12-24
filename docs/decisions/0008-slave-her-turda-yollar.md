# 0008 — Slave'ler durumunu her turda yollar

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Karar:**
- S1–S4'ün hepsinin slotu var. S3 "valf açık", S4 "bant çalışıyor" gibi durumunu her turda bildirir (M = 1).
- S1 (Class A) yalnızca kendi slotunda uyanır. Yolladıktan sonra iki kısa pencere dinler.
- S3 (Class B) her N beacon'da bir uyanır, kendisine iş var mı diye bakar. N bir ayardır.

**Neden:** PLC'nin okuduğu tablo en çok bir tur, yani 10 saniye eski olur. CEVAP YOK çıkan bir komutta valfin gerçek konumu da sonraki turda öğrenilir.

**Alternatifler:** S3 durumunu 10 dakikada bir yollar (M = 60). Hesaba göre 2.400 mAh pil yaklaşık 3 yıl gider. 24 Aralık'ta önerildi, seçilmedi. M de N gibi ayar olduğu için protokol değişmeden sonra denenebilir.

**Sonuç / bedeli:** Pili en çok gönderme bitirir. 2.400 mAh pil, 14 dBm'de, S3'e hesaba göre 6–10 ay gider. Kabuller: N = 1, imzalı 17 baytlık paket (52 ms), gönderirken 45–90 mA, beacon başına 64 ms ve 10 mA dinleme, uykuda 12 µA. Vananın motoru ve pilin kendi kendine boşalması hesapta yok. Akımlar ilk kartta ölçülecek. Komut kayıp yoksa en geç N × 10 saniyede ulaşır.

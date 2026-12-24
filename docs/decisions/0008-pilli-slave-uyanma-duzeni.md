# 0008 — Pilli slave'ler ne zaman uyanır

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Karar:**
- S3 (pilli vana) her beacon'da uyanır (N = 1), kendi durumunu 60 turda bir, yani 10 dakikada bir yollar (M = 60).
- S1 (pilli sıcaklık) göndermeden önce beacon'ı dinler ve saatini düzeltir. Kendisine komut varsa bunu da o beacon'da öğrenir.

**Neden:** Pili asıl gönderme bitiriyor. 2.400 mAh pille hesap:

| Düzen | Ortalama akım | Pil ömrü |
|---|---|---|
| N = 1, M = 1 | 0,70 mA | yaklaşık 5 ay |
| N = 1, M = 60 | 0,09 mA | yaklaşık 3 yıl |

Kabuller: 22 dBm'de 118 mA ile 52 ms gönderme, beacon başına 10 mA ile 64 ms dinleme, uykuda 12 µA. Vananın motoru ve pilin kendi kendine boşalması hesapta yok. Akımlar ilk kartta ölçülecek.

S1 için sebep saat. 20 ppm'lik kristal 10 dakikada 12 ms kayar, iki tarafta birden kayınca 24 ms olur. Birkaç gönderimden sonra 70 ms'lik slot kaçar.

**Alternatifler:** S3'ü daha seyrek uyandırmak (N = 6). Pil 8 yılı görür ama komut 60 saniye gecikebilir.

**Sonuç / bedeli:** Kayıp yoksa komut S3'e yaklaşık 10 saniye içinde ulaşır, kaçan her deneme bir tur ekler. S3'ün düzenli durum paketi 10 dakikaya kadar eski olabilir. Vana hareketini bitirince ayrıca haber verir.

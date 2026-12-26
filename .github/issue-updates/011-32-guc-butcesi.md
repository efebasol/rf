---
issue: 11
check: 1,2,3
---

### Sonuçlar

Buradaki değerler hesaptır, ölçüm #22'de yapılacak. ERC sonucu blok çizilince eklenecek.

**Karar:** İki radyo aynı anda tam güçte (+22 dBm) göndermez, firmware bunu engeller. Kart 500 mA'lik USB 2.0 portuna göre tasarlanır.

**3,3 V yükleri (LDO çıkışı)**

| Yük | En yüksek | Kaynak |
|---|---|---|
| 2 × Ra-01SH, ikisi de TX | 280 mA | [Ra-01SH V1.1](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf), s. 5: modül başına 140 mA |
| STM32F103C8T6 | 50 mA | [STM32F103C8](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf), Tablo 13: 72 MHz, bütün çevre birimleri açık, 85 °C |
| CH340N | 12 mA | [CH340 3D](https://www.hestore.hu/prod_getfile.php?id=21171), bölüm 6.3: VCC = V3 = 3,3 V. USB bacakları hariç |
| 4 LED, 1 kΩ | 13 mA | Hesap: 4 × 3,3 V / 1 kΩ, LED gerilimi 0 V sayıldı |
| Header'lar | 50 mA | Tasarım sınırı, iki header'ın toplamı |
| **Toplam** | **405 mA** | |

**5 V yükleri (USB girişi)**

| Yük | En yüksek | Kaynak |
|---|---|---|
| LDO | 405 mA | Üstteki toplam |
| Hub FE1.1S | 42 mA | [FE1.1s Rev. 1.0](https://cdn-shop.adafruit.com/product-files/2991/FE1.1s%20Data%20Sheet%20%28Rev.%201.0%29.pdf): High-Speed host, 2 Full-Speed cihaz. Tipik değer, belgede en yüksek yok |
| A1 (ST-Link modülü) | 60 mA | Tahmin, datasheet'i yok. Ölçülecek |
| **Toplam** | **507 mA** | |

**USB akımı, sınır 500 mA**

| Durum | USB toplamı | Sonuç |
|---|---|---|
| İki radyo +22 dBm | 507 mA | Sınırı aşıyor, desteklenmiyor |
| Bir radyo +22 dBm, diğeri RX (4,2 mA) | 371 mA | Uygun, 129 mA pay |

**LDO sıcaklığı**

Tj = ortam + (VBUS − 3,3 V) × akım × RthJA. RthJA 120 °C/W, çalışma sınırı 125 °C ([LDL1117 belgesinin kopyası](https://pdf.elecfans.com/STMICROELECTRONICS/LDL1117S12R.html), ST'nin PDF'i ile karşılaştırılacak).

| Durum | LDO akımı | VBUS | 25 °C | 40 °C |
|---|---|---|---|---|
| İki radyo +22 dBm | 405 mA | 5,00 V | 107,6 °C | 122,6 °C |
| İki radyo +22 dBm | 405 mA | 5,25 V | 119,8 °C | 134,8 °C, sınırı aşıyor |
| Bir radyo +22 dBm, diğeri RX | 269 mA | 5,00 V | 79,9 °C | 94,9 °C |
| Bir radyo +22 dBm, diğeri RX | 269 mA | 5,25 V | 88,0 °C | 103,0 °C |

LDL1117S33R bu kuralla uygun. Sırt pad'i (+3V3) geniş bakıra bağlanır, böylece RthJA düşer.

---
issue: 11
check: all
close: completed
---

F1 seçildi ve şemaya eklendi, kabul kriterleri sağlandı. Fiziksel ölçümler #22'de. USB-C konnektörünün (J2) ve F1'in footprint kontrolü #33'te.

### Sonuçlar

Buradaki değerler hesaptır, ölçüm #22'de yapılacak. ERC (KiCad 10): 0 hata. Netlist'te bu bloğun bağlantıları B2 ve B3 ile aynı.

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

Tj = ortam + (VBUS − 3,3 V) × akım × RthJA. RthJA 120 °C/W, çalışma sınırı 125 °C (ST DS12022 Rev 7, Tablo 3).

| Durum | LDO akımı | VBUS | 25 °C | 40 °C |
|---|---|---|---|---|
| İki radyo +22 dBm | 405 mA | 5,00 V | 107,6 °C | 122,6 °C |
| İki radyo +22 dBm | 405 mA | 5,25 V | 119,8 °C | 134,8 °C, sınırı aşıyor |
| Bir radyo +22 dBm, diğeri RX | 269 mA | 5,00 V | 79,9 °C | 94,9 °C |
| Bir radyo +22 dBm, diğeri RX | 269 mA | 5,25 V | 88,0 °C | 103,0 °C |

LDL1117S33R bu kuralla uygun. Sırt pad'i (+3V3) geniş bakıra bağlanır, böylece RthJA düşer.

**Ani yük (RX'ten TX'e geçiş)**

| Hesap | Düşüm | Dayanak |
|---|---|---|
| Beklenen | 13 mV | LDL1117 datasheet'i, Figure 26: 1,19 A'lik sıçramada yaklaşık 110 mV (4,7 µF, 5 V'luk model). 0,136 A'e oranlandı |
| Kötümser üst sınır | 204 mV | LDO 30 µs hiç tepki vermiyor, kondansatörlerden 20 µF kalmış sayıldı |

Pay 600 mV: 3,3 V'tan Ra-01SH'nin alt sınırı olan 2,7 V'a kadar.

**Takma anı, sınır 10 µF** ([TI, USB 2.0 inrush](https://ti.com/document-viewer/TPS2062A/datasheet/GUID-1EFB7151-A002-447F-9502-48F5EC38F663))

| +5V'a bağlı | Seçilen | Dayanak |
|---|---|---|
| LDO girişi | 1 µF | LDL1117 datasheet'i, bölüm 6.2: en az 1 µF |
| Hub VDD5 | 4,7 µF + 100 nF | Tasarım seçimi, datasheet değer vermiyor |
| **Toplam, A1 hariç** | **5,8 µF** | A1'in girişi için 4,2 µF kalıyor. A1'inki bilinmiyor |

**Sigorta F1: Littelfuse 1206L075/16WR** ([datasheet](https://www.farnell.com/datasheets/3767642.pdf))

Tutma 0,75 A, atma 1,5 A (20 °C), en yüksek 16 V, R1max 0,29 Ω. Yük 371 mA (bir radyo +22 dBm, diğeri RX).

| Ortam | Tutma akımı | Yükün oranı |
|---|---|---|
| 20 °C | 0,75 A | %49 |
| 40 °C | 0,65 A | %57 |
| 60 °C | 0,54 A | %69 |

| Kontrol | Hesap | Sonuç |
|---|---|---|
| Gerilim düşümü | 0,371 A × 0,29 Ω | 108 mV |
| Hub'a kalan | 4,75 V − 0,108 V | 4,64 V. FE1.1S sınırı 4,5 V |
| Isınma | (0,371 A)² × 0,29 Ω | 40 mW |

**Koruma ve pay:** Kısa devrede F1 kesin olarak 1,5 A'de atar. USB portu daha azında keserse korumayı port yapar, portun sınırı bilinmiyor. 500 mA'lik porta göre 129 mA pay var. Port gerilimi 4,75 V'un altına inerse hub'ın payı azalır, bu yüzden kart USB'den beslenen bir hub'a takılmaz.

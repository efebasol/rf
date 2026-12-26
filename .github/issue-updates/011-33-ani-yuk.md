---
issue: 11
replace_body: true
---

### Alan

Donanım

### Kart

devboard

### Amaç

Kartın tek güç ve veri girişi olan USB-C'yi, ESD korumasını, sigortayı ve 5 V'tan 3,3 V üreten LDO'yu çizmek. Hub, CH340N, MCU ve radyolar bu bloktan beslendiği için önce güç bütçesi hesaplanır, sonra çizilir.

### Yapılacaklar

- [x] Güç bütçesi: tipik ve en yüksek eşzamanlı yük, iki radyonun aynı anda TX yaptığı durum dahil
- [x] USB kaynağının verebileceği akım ile en yüksek yük karşılaştırıldı
- [x] LDO kayıp gücü ve junction temperature hesabı
- [ ] Transient response, protection ve power margin değerlendirildi
- [ ] USB-C 16 pin: VBUS (A4, A9, B4, B9) F1 üzerinden +5V'a. GND ve gövde GND'ye. SBU boş.
- [ ] CC1 ve CC2'ye ayrı ayrı 5,1 kΩ GND'ye
- [ ] USBLC6-2SC6: D− 1-6, D+ 3-4, 2 GND, 5 VBUS. Konnektörün dibinde. İki kanal aynı, yol kolaylaşıyorsa yer değiştirebilirler.
- [ ] F1: 0,75 A tutma akımlı resetlenebilir sigorta, güç bütçesiyle karşılaştırıldı
- [ ] LDL1117S33R: 1 GND, 2 çıkış (+3V3, sırt pad'i de çıkış), 3 giriş (+5V). Girişe 1 µF, çıkışa 10 µF.
- [ ] 5V ve 3V3 test noktaları

### Kritik noktalar

- Her varsayım ilgili datasheet'e bağlanır. Listedeki akım değerleri tahmindir.
- Fiziksel ölçümler #22'de yapılır. Hesap ile ölçüm ayrı yazılır.
- CC dirençleri olmazsa bazı bilgisayarlar ve USB-C adaptörler 5 V vermez.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Devboard · B2–B3](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf)
- [LDL1117](https://www.st.com/en/power-management/ldl1117.html)

### Kabul kriterleri

- Güç bütçesi yazılı, her satırın kaynağı var ve seçilen LDO ile sigorta buna uyuyor.
- Blok şemada ve listeyle aynı. ERC'de bu bloğa ait hata yok.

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

F1 hesabı ertelendi, model seçilince yapılacak.

### Bağlı issue'lar

#12, #22, #33

### Öncelik

Yüksek

---
issue: 16
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Protokol yazarken debug'ı kolaylaştıran her şeyi eklemek: mantık analizörü için radyo header'ları, osiloskop için debug pinleri, rol seçen jumper'lar, ileride Modbus ve sensör denemek için header'lar, LED'ler, butonlar, test noktaları ve montaj delikleri.

### Yapılacaklar

- [ ] 2 × 1×8 radyo ölçüm header'ı: SCK, MISO, MOSI, NSS, BUSY, DIO1, RST, GND
- [ ] Debug header'ı 1×4: PA15, PB3, PB4, GND
- [ ] JP1 (PB8) ve JP2 (PB9): jumper GND'ye çeker
- [ ] Modbus header'ı 1×5: 3V3, GND, DE (PA1), TX (PA2), RX (PA3). Serigrafiye "yalnızca 3,3 V modül" yaz.
- [ ] I2C header'ı 1×4: GND, 3V3, SCL (PB6), SDA (PB7), 4,7 kΩ pull-up yerleri
- [ ] 4 LED: güç, durum (PC13), RF1 (PA11), RF2 (PA12), 1 kΩ
- [ ] Kullanıcı butonu (PB5)
- [ ] En az dört GND test noktası
- [ ] 4 × M3 delik, köşelerde

### Kritik noktalar

- Rol tablosu B7’de. Jumper yok 0, takılı 1 demektir ve bunlar mantıksal değerlerdir: jumper pini GND'ye çektiği için takılıyken GPIO düşük okunur.
- Boşta GPIO kalmadı, pinler pin tablosuyla birebir aynı olmalı.
- PA3 5 V'a dayanmaz, Modbus header'ına 5 V'luk modül takılmaz.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Pin tablosu](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) · [Devboard · B4 ve B6](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)

### Kabul kriterleri

- Bütün header'lar, LED'ler, butonlar ve test noktaları şemada.
- ERC'de bu bloğa ait hata yok.

### Sonuçlar

ERC sonucu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17, #23, #33

### Öncelik

Orta

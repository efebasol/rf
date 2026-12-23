---
issue: 16
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Protokol yazarken debug'ı kolaylaştıran her şey eklenir: mantık analizörü için radyo header'ları, osiloskop için debug pinleri, kodu değiştirmeden rol seçen jumper'lar, ileride Modbus ve sensör denemek için header'lar, LED'ler, butonlar, test noktaları ve montaj delikleri. Boşta GPIO kalmadığı için pinler listenin 3. bölümüyle birebir aynı olmalı.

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

### Ne zaman bitmiş sayılır

Bütün header'lar, LED'ler, butonlar ve test noktaları şemada. ERC'de hata yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#15, #17

### Öncelik

Düşük

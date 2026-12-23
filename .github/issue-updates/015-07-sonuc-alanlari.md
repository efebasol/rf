---
issue: 15
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Kartın asıl işi olan iki Ra-01SH (SX1262) modülü çizilir: SPI ve kontrol hatları, besleme ve anten çıkışı. revA'dan farklı olarak TXEN, RXEN, DIO2 ve DIO3 bağlanmıyor. Anten anahtarını SX1262 kendisi çeviriyor, radyo 7 pinle çalışıyor. Akım ölçme jumper'ı ve boş kondansatör/ESD yerleri ilk kartta ölçüm ve deneme yapabilmek için konuyor.

Pinler: [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 3. bölüm.

### Yapılacaklar

- [ ] SCK, MISO, MOSI, NSS, RST, BUSY, DIO1 tablodaki pinlere
- [ ] Modülün 5 (TXEN), 7 (DIO2), 8 (DIO3) ve 11 (RXEN) numaralı pinleri hiçbir yere bağlanmaz
- [ ] NSS'e 10 kΩ pull-up. SCK, MOSI ve MISO'ya 33 Ω seri direnç.
- [ ] Her modüle 10 µF + 100 nF, yanına 47 µF için boş yer
- [ ] Besleme hattına akım ölçme jumper'ı, RF1 3V3 ve RF2 3V3 test noktaları
- [ ] Pi ağı: seri 0 Ω takılı, paraleller boş. Antene ESD diyodu (0,5 pF altı) için boş yer.
- [ ] 2 × SMA

### Ne zaman bitmiş sayılır

İki radyo şemada, pinler listenin 3. bölümüyle aynı. ERC'de bu bloğa ait hata yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17

### Öncelik

Orta

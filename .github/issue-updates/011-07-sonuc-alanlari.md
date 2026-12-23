---
issue: 11
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Kartın tek güç ve veri girişi USB-C. Bu blokta konnektör, D+/D− hattını koruyan ESD diyodu, aşırı akıma karşı resetlenebilir sigorta ve 5 V'tan 3,3 V üreten LDL1117 çizilir. CC dirençleri olmazsa bazı bilgisayarlar ve USB-C adaptörler 5 V vermez. Hub, CH340G, MCU ve radyolar bu bloktan beslendiği için şemaya ilk bu girer.

### Yapılacaklar

- [ ] USB-C 16 pin: VBUS (A4, A9, B4, B9) F1 üzerinden +5V'a. GND ve gövde GND'ye. SBU boş.
- [ ] CC1 ve CC2'ye ayrı ayrı 5,1 kΩ GND'ye
- [ ] USBLC6-2SC6: D− 1-6, D+ 3-4, 2 GND, 5 VBUS. Konnektörün dibinde. İki kanal aynı, yol kolaylaşıyorsa yer değiştirebilirler.
- [ ] F1: 0,75 A tutma akımlı resetlenebilir sigorta
- [ ] LDL1117S33R: 1 GND, 2 çıkış (+3V3, sırt pad'i de çıkış), 3 giriş (+5V). Giriş ve çıkışa 10 µF.
- [ ] 5V ve 3V3 test noktaları

### Ne zaman bitmiş sayılır

Blok şemada, listenin 2. ve 4. bölümüyle aynı. ERC'de bu bloğa ait hata yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#9, #12

### Öncelik

Yüksek

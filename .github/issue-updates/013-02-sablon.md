---
issue: 13
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Log için USART1'i USB'ye çeviren CH340G'nin şemasını çiz.

Sembol `Interface_USB:CH340G`, footprint `SOIC-16_3.9x9.9mm_P1.27mm`.

### Yapılacaklar

- [ ] 1 GND, 4 V3 ve 16 VCC +3V3'e (VCC'ye 100 nF)
- [ ] 2 TXD → PA10, 3 RXD → PA9
- [ ] 5 UD+ ve 6 UD− 0 Ω ile hub'a
- [ ] Y2 12 MHz, iki uca 22 pF. Kristal 16-20 pF yük, en fazla ±50 ppm, en fazla 50 Ω ESR.
- [ ] 9-15 boş

### Ne zaman bitmiş sayılır

CH340G şemada, listenin 4. bölümüyle aynı. ERC'de bu bloğa ait hata yok.

### Bağlı issue'lar

#12

### Öncelik

_No response_

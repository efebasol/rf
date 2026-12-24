---
issue: 13
title: "[M1-06] CH340G"
milestone: M1 — Hardware Design
labels_add: öncelik: yüksek
labels_remove: öncelik: orta
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

STM32'nin USART1 logunu USB'ye çeviren CH340G'yi çizmek. Log bu kartın en önemli işi. MCU'ya ilk program da bu yoldan (UART bootloader) yüklenir, hub atlandığında da çalışmaya devam eder.

### Yapılacaklar

- [ ] 1 GND, 4 V3 ve 16 VCC +3V3'e (VCC'ye 100 nF)
- [ ] 2 TXD → PA10, 3 RXD → PA9
- [ ] 5 UD+ ve 6 UD− 0 Ω ile hub'a
- [ ] Y2 12 MHz, iki uca 22 pF. Kristal 16-20 pF yük, en fazla ±50 ppm, en fazla 50 Ω ESR.
- [ ] 9-15 boş

### Kritik noktalar

- TXD ile RXD çapraz bağlanır.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 4. bölüm
- Sembol `Interface_USB:CH340G`, footprint `SOIC-16_3.9x9.9mm_P1.27mm`

### Kabul kriterleri

- CH340G şemada, listenin 4. bölümüyle aynı.
- ERC'de bu bloğa ait hata yok.

### Sonuçlar

ERC sonucu ve pin karşılaştırması.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#12, #33

### Öncelik

Yüksek

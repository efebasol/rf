---
issue: 18
title: "[M1-12] PCB yerleşimi"
milestone: M1 — Hardware Design
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Parçaları karta yerleştirmek. Yerleşimi üç şey belirliyor: iki anten birbirini bastırmasın diye SMA'lar kartın iki ucunda, SPI hatları kısa kalsın diye modüllerin SPI kenarı MCU'ya bakıyor, USB hatları kısa kalsın diye USB köşesi alt kenarda toplanıyor.

### Yapılacaklar

- [ ] SMA'lar üst kenarın iki ucunda, aralarında en az 70 mm. Modüller hemen altlarında.
- [ ] RF1 sağda, RF2 solda. RF1 saat yönünde 90°, RF2 dönmez, MCU 180°.
- [ ] SCK/MOSI çaprazlaması MCU ile modül arasında, alt katmanda ve kısa
- [ ] USB-C, hub, CH340G ve A1 alt kenarda (PDF'in 1. sayfası)
- [ ] Hub USB-C'nin hemen arkasında, saat yönünde 90° dönük. 15 ve 16 USB-C'ye, 8-11 öbür tarafa bakar.
- [ ] CH340G hub'ın solunda, 180° dönük. UD+ ve UD− hub'a bakar.
- [ ] A1 hub'ın sağında, USB ucu hub'a bakıyor. Sağ alt köşedeki M3 vidasının başı CLK pad'ine değmiyor.
- [ ] A1'in kristalli yüzü alta bakar, altında pencere var. Pencereden hat geçmez, yollar çevresinden dolaşır.
- [ ] Alt yüzde yalnızca küçük R ve C. RF hattının, modüllerin ve kristallerin altı boş.

### Kritik noktalar

- #33 tamamlanmadan başlamaz.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 5. bölüm
- [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf), 1. sayfa

### Kabul kriterleri

- Bütün parçalar yerleşti, yukarıdaki maddeler sağlanıyor.

### Sonuçlar

Yerleşimin görüntüsü ve denetim notu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#19, #33

### Öncelik

Yüksek

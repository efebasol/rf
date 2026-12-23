---
issue: 18
replace_body: true
milestone: M2 revB gerber
milestone_desc: Yerleşim, hatlar ve son kontrol. Kapı: #20 (gerber üreticiye gittikten sonraki her hata tel ya da yeni sipariş).
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Parçalar karta yerleştirilir. Yerleşimi üç şey belirliyor: iki anten birbirini bastırmasın diye SMA'lar kartın iki ucunda, SPI hatları kısa kalsın diye modüllerin SPI kenarı MCU'ya bakıyor, USB hatları kısa kalsın diye USB köşesi (USB-C, hub, CH340G, A1) alt kenarda toplanıyor. USB köşesinin yerleşimi [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf) 1. sayfada.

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

### Ne zaman bitmiş sayılır

Bütün parçalar yerleşti, yukarıdaki maddeler sağlanıyor.

### Bağlı issue'lar

#11–#16, #19

### Öncelik

Yüksek

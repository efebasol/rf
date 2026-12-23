---
title: "revB şema: FE1.1S hub ve hub atlama"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
Pin tablosu [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 4. bölümde, çizimi [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf) 3. sayfada. Sembol `Interface_USB:FE1.1s`, footprint `SSOP-28_3.9x9.9mm_P0.635mm`.

- [ ] Tablodaki bütün pinler: Y1 12 MHz (yük kondansatörü yok), REXT 2,7 kΩ %1, XRSTJ/VBUSM/BUSJ ayrı ayrı 100 kΩ ile pin 21'e, OVCJ pin 21'e, VDD5/VD33/VD18 kondansatörleri
- [ ] Pin 21 (hub'ın 3,3 V'u) kartın +3V3 hattına **bağlanmaz**
- [ ] Port 2 → USB-A (1 +5V, 2 D−, 3 D+, 4 GND). Port 1 → CH340G.
- [ ] Hub atlama: altı 0 Ω yeri. USB-C ile hub arası ve hub ile CH340G arası takılı, USB-C ile CH340G arası boş.
- [ ] Hub'ın 3,3 V'u için test noktası

Not: Hub'ın Rev. B'si gelirse pin 12 ve 28'deki kondansatörler takılmaz.

---
title: "revB: Test noktaları (TP) ekle"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
#3'ün devamı. revA'da kart küçük tutulmaya çalışıldığı için test noktalarına yer kalmadı. Yolların yoğunluğu yüzünden hatları test noktalarına çekmek de pek mümkün değildi.

Net adları güncel `pinmap.md`'deki gibi. Yer kaplamaması için 1 mm SMD pad kullanılabilir.

## Besleme
- [ ] 5V
- [ ] 3V3
- [ ] VDDA
- [ ] RF1_3V3 (R5'in modül tarafı)
- [ ] RF2_3V3 (R6'nın modül tarafı)
- [ ] GND: RF1 yanı, RF2 yanı, MCU yanı (osiloskop probunun toprak klipsi için)

## SPI (her iki radyo için ayrı)
- [ ] SCK
- [ ] MOSI
- [ ] MISO
- [ ] NSS

## RF kontrol (her iki radyo için ayrı)
- [ ] BUSY
- [ ] DIO1
- [ ] DIO2
- [ ] DIO3
- [ ] RXEN
- [ ] TXEN
- [ ] RST

## UART
- [ ] TX
- [ ] RX

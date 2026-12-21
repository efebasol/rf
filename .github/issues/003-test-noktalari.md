---
title: Test noktaları (TP) ekle
labels: tür: görev, alan: donanım, kart: devboard, rev: A
---
Ölçüm ve hata ayıklama için şemaya test noktaları eklenecek. Yer kaplamaması için 1 mm SMD pad kullanılabilir.

## Besleme
- [ ] 5V
- [ ] 3V3
- [ ] VDDA
- [ ] 3V3_RF1 (RF1 modülünün beslemesi, 0Ω direncin modül tarafı, #4)
- [ ] 3V3_RF2 (RF2 modülünün beslemesi, 0Ω direncin modül tarafı, #4)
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

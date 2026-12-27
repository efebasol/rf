| STM32F103C8T6 · revB | [Excalidraw B4–B5](devboard.excalidraw) |
|---|---|
| Tasarım planı | [Netlist doğrulaması #17](https://github.com/efebasol/rf/issues/17) |
| Otomatik üretim | `python3 tools/pinmap.py` |

| Sinyal | Ra-01SH | RF1 · SPI1 | RF2 · SPI2 |
|---|---|---|---|
| SCK | 12 | PA5 (15) | PB13 (26) |
| MISO | 13 | PA6 (16) | PB14 (27) |
| MOSI | 14 | PA7 (17) | PB15 (28) |
| NSS | 15 | PA4 (14) | PB12 (25) |
| BUSY | 10 | PB0 (18) | PB11 (22) |
| DIO1 | 6 | PB1 (19) | PB10 (21) |
| RST | 4 | PA0 (10) | PA8 (29) |

| Bacak | Pin | İşlev | Bacak | Pin | İşlev |
|---|---|---|---|---|---|
| 1 | VBAT | +3V3 | 25 | PB12 | RF2 NSS |
| 2 | PC13 | durum LED'i | 26 | PB13 | RF2 SCK |
| 3 | PC14 | 32,768 kHz | 27 | PB14 | RF2 MISO |
| 4 | PC15 | 32,768 kHz | 28 | PB15 | RF2 MOSI |
| 5 | PD0 | 8 MHz | 29 | PA8 | RF2 RST |
| 6 | PD1 | 8 MHz | 30 | PA9 | log TX |
| 7 | NRST | RESET | 31 | PA10 | log RX |
| 8 | VSSA | GND | 32 | PA11 | RF1 LED'i |
| 9 | VDDA | 3,3 V, ferritten | 33 | PA12 | RF2 LED'i |
| 10 | PA0 | RF1 RST | 34 | PA13 | SWDIO |
| 11 | PA1 | RS485 DE | 35 | VSS | GND |
| 12 | PA2 | RS485 TX | 36 | VDD | +3V3 |
| 13 | PA3 | RS485 RX | 37 | PA14 | SWCLK |
| 14 | PA4 | RF1 NSS | 38 | PA15 | debug 1 |
| 15 | PA5 | RF1 SCK | 39 | PB3 | debug 2 |
| 16 | PA6 | RF1 MISO | 40 | PB4 | debug 3 |
| 17 | PA7 | RF1 MOSI | 41 | PB5 | kullanıcı butonu |
| 18 | PB0 | RF1 BUSY | 42 | PB6 | I2C SCL |
| 19 | PB1 | RF1 DIO1 | 43 | PB7 | I2C SDA |
| 20 | PB2 | BOOT1, 10 kΩ GND | 44 | BOOT0 | BOOT butonu |
| 21 | PB10 | RF2 DIO1 | 45 | PB8 | JP1, dahili pull-up, takılınca GND |
| 22 | PB11 | RF2 BUSY | 46 | PB9 | JP2, dahili pull-up, takılınca GND |
| 23 | VSS | GND | 47 | VSS | GND |
| 24 | VDD | +3V3 | 48 | VDD | +3V3 |

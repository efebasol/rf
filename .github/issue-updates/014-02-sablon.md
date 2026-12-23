---
issue: 14
replace_body: true
title: revB şema: MCU çekirdeği, SWD ve ST-Link modülü
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

STM32F103'ün çekirdek devresini, jumper'lı SWD header'ını ve karta lehimlenecek ST-Link modülünün (A1) bağlantısını çiz. A1 pin tablosu listenin 4. bölümünde.

### Yapılacaklar

- [ ] Her VDD'ye 100 nF, toplamda bir 10 µF. VDDA'ya ferrit, 100 nF ve 1 µF.
- [ ] 8 MHz kristal (X1, 2 × 30 pF) ve 32,768 kHz kristal (X2, 2 × 4,7 pF)
- [ ] BOOT0 10 kΩ ile GND'ye, BOOT butonu 3V3'e. BOOT1 (PB2) 10 kΩ ile GND'ye.
- [ ] NRST: 10 kΩ pull-up, 100 nF, RESET butonu
- [ ] SWD: 2×3 header ve 2 jumper. Satırlar CLK, DIO, GND. Bir sütun A1'e, öbür sütun MCU'ya (PA14 SWCLK, PA13 SWDIO) gider. Jumper'lar takılıyken A1 bu kartı programlar, çıkarınca A1 ile ikinci kart ya da MCU'ya harici ST-Link.
- [ ] A1, ST-Link modülü (`rf_symbols:STLINK_V2_Mini`, footprint `rf_footprints:STLINK_V2_Mini`): 1 VBUS → +5V, 2 D− → hub 8 (DM2), 3 D+ → hub 9 (DP2), 4, 7, 12 ve MP → GND, 10 CLK ve 11 DIO → SWD header'ın A1 tarafı
- [ ] A1'in 5 (RST) ve 6 (SWIM) pinleri boş. 3.3V (8, 13) ve 5.0V (9, 14) pinleri boş, kartın +3V3 hattına bağlanmaz.

### Ne zaman bitmiş sayılır

MCU çekirdeği, SWD header'ı, jumper'lar ve A1 şemada. ERC'de bu bloğa ait hata yok.

### Bağlı issue'lar

#12, #25

### Öncelik

_No response_

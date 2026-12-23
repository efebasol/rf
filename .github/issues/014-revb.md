---
title: "revB şema: MCU çekirdeği, SWD ve ST-Link modülü"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
number: 14
---
- [ ] Her VDD'ye 100 nF, toplamda bir 10 µF. VDDA'ya ferrit, 100 nF ve 1 µF.
- [ ] 8 MHz kristal (X1, 2 × 30 pF) ve 32,768 kHz kristal (X2, 2 × 4,7 pF)
- [ ] BOOT0 10 kΩ ile GND'ye, BOOT butonu 3V3'e. BOOT1 (PB2) 10 kΩ ile GND'ye.
- [ ] NRST: 10 kΩ pull-up, 100 nF, RESET butonu
- [ ] SWD header 1×4: GND, SWCLK, SWDIO, NRST
- [ ] USB-A dişi 90°, kart kenarında dışa bakar

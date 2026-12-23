---
title: "revB şema: USB-C girişi ve besleme"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
- [ ] USB-C 16 pin: VBUS (A4, A9, B4, B9) F1 üzerinden +5V'a. GND ve gövde GND'ye. SBU boş.
- [ ] CC1 ve CC2'ye ayrı ayrı 5,1 kΩ GND'ye
- [ ] USBLC6-2SC6: D+ 1-6, D− 3-4, 2 GND, 5 VBUS. Konnektörün dibinde.
- [ ] F1: 0,75 A tutma akımlı resetlenebilir sigorta
- [ ] LDL1117S33R: 1 GND, 2 çıkış (+3V3, sırt pad'i de çıkış), 3 giriş (+5V). Giriş ve çıkışa 10 µF.
- [ ] 5V ve 3V3 test noktaları

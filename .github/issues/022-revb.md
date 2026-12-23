---
title: "revB: kart gelince adım adım çalıştırma"
labels: tür: görev, alan: donanım, alan: firmware, kart: devboard, rev: B
---
Hepsini birden dizme, her adımı görmeden sonrakine geçme.

- [ ] Boş kartta 5V-GND ve 3V3-GND arasında kısa devre yok
- [ ] USB-C, F1, LDO, hub ve CH340G dizildi. 5V, 3V3 ve hub'ın 3,3 V'u doğru. Bilgisayarda hub (1A40:0101) ve CH340 (1A86:7523) görünüyor.
- [ ] CH340G loopback (TXD ile RXD köprülü) çalışıyor
- [ ] MCU dizildi, ST-Link (0483:3748) görünüyor, çip kimliği 0x410
- [ ] LED yakan ve log yazan ilk program çalışıyor
- [ ] RF1 ve RF2: 0x0740/0x0741 register'larından resetten sonra 0x14 / 0x24 okunuyor
- [ ] Antenler takılı, −9 dBm'de iki radyo arasında paket gidiyor
- [ ] İkinci kart dizildi, menzil testine geçildi

Kurallar ([revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 8. bölüm): antensiz gönderme yok, aynı kartta −9 dBm, 22 dBm sadece kartlar uzaktayken ve 50 Ω sonlandırıcıyla, ST-Link kablolarını dongle'ın üstündeki yazıya göre tak.

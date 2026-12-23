---
issue: 22
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Kart gelince bloklar tek tek dizilir, her biri ölçülerek çalıştırılır. Hepsi birden dizilirse bir kısa devrenin ya da yanlış footprint'in hangi blokta olduğu bulunamaz. Sıra: güç → USB → log → MCU → ST-Link → radyolar → ikinci kart.

Kurallar ([revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 8. bölüm): antensiz gönderme yok, aynı kartta −9 dBm, 22 dBm sadece kartlar uzaktayken ve 50 Ω sonlandırıcıyla, harici ST-Link'i jumper'lar takılıyken bağlama.

### Yapılacaklar

- [ ] Boş kartta 5V-GND ve 3V3-GND arasında kısa devre yok
- [ ] USB-C, F1, LDO, hub ve CH340G dizildi. 5V, 3V3 ve hub'ın 3,3 V'u doğru. Bilgisayarda hub (1A40:0101) ve CH340 (1A86:7523) görünüyor.
- [ ] CH340G loopback (TXD ile RXD köprülü) çalışıyor
- [ ] MCU dizildi. BOOT basılıyken RESET, LED yakıp log yazan ilk program CH340G üzerinden yüklendi ve çalışıyor.
- [ ] A1 başka bir ST-Link ile denendi, lehimlendi, jumper'lar takıldı (#26). Bilgisayarda ST-Link (0483:3748) görünüyor, CubeIDE'den debug açılıyor, çip kimliği 0x410.
- [ ] RF1 ve RF2: 0x0740/0x0741 register'larından resetten sonra 0x14 / 0x24 okunuyor
- [ ] Antenler takılı, −9 dBm'de iki radyo arasında paket gidiyor
- [ ] İkinci kart dizildi, menzil testine geçildi

### Ne zaman bitmiş sayılır

İki kart da çalışıyor ve menzil testine hazır.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#21, #23, #26

### Öncelik

Yüksek

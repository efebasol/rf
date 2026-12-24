---
title: "[M2-05] SX1262 driver ve radyo arayüzü doğrulaması"
milestone: M2 — Hardware Bring-up
labels: tür: görev, alan: firmware, kart: devboard, rev: B, öncelik: yüksek
---
### Alan

Firmware

### Kart

devboard

### Amaç

İki SX1262'yi süren firmware katmanını yazmak ve gerçek kartta doğrulamak. Protokol kodu radyoya yalnız bu sürücü üzerinden erişecek.

### Yapılacaklar

- [ ] SPI üzerinden komut gönderme, register okuma ve yazma
- [ ] Her komuttan önce BUSY bekleniyor, bekleme zaman aşımlı
- [ ] Reset sırası
- [ ] DIO1 interrupt'ı: TX done, RX done, timeout, CRC hatası
- [ ] `SetDIO2AsRfSwitchCtrl(1)`, DIO3 ayarı yapılmıyor
- [ ] Radyo ayarları: frekans, SF, BW, CR, preamble, TX power
- [ ] RF1 ve RF2'de resetten sonra 0x0740/0x0741 register'ları 0x14 / 0x24 okunuyor
- [ ] RF1 → RF2 ve RF2 → RF1 birer ham paket ulaşıyor
- [ ] TX sırasında çekilen akım ölçüldü, #11'deki hesapla ve #22'deki tabloyla karşılaştırıldı

### Kritik noktalar

- Antensiz gönderme yok. İki anten aynı karttayken güç −9 dBm'de kalır.
- Sürücü iki radyo için aynı koddur, pin bilgisi dışarıdan verilir.
- Sürücü paket formatını bilmez, protokol de HAL'i bilmez.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 3., 6. ve 8. bölüm
- [SX1261/2 datasheet](https://cdn.sparkfun.com/assets/6/b/5/1/4/SX1262_datasheet.pdf)
- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), C frame'i

### Kabul kriterleri

- İki radyoda da register okuma, BUSY, reset ve DIO1 çalışıyor.
- İki yönde ham paket alınıyor.

### Sonuçlar

Register okuma logu, iki yönün paket logu ve TX akımı ölçümü.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #23

### Öncelik

Yüksek

---
title: "STLINK_V2_Mini: ana karta lehimlemeden önce başka bir ST-Link ile test et"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Sökülmüş ST-Link V2 klonu (30 × 15 mm) ana karta doğrudan lehimlenecek. Lehimlendikten sonra sökmek zor olduğu için kart önce başka bir ST-Link ile denenecek, pinleri ölçülecek, sonra takılacak.

Dosyalar:
- Sembol: [`hardware/lib/rf_symbols.kicad_sym`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_symbols.kicad_sym) (`STLINK_V2_Mini`)
- Footprint: [`hardware/lib/rf_footprints.pretty/STLINK_V2_Mini.kicad_mod`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_footprints.pretty/STLINK_V2_Mini.kicad_mod)
- 3B model: [`hardware/lib/3dmodels/STLINK_V2_Mini.step`](https://github.com/efebasol/rf/blob/main/hardware/lib/3dmodels/STLINK_V2_Mini.step)

### Yapılacaklar

**Lehimlemeden önce**
- [ ] Kartı başka bir ST-Link ile test et
- [ ] USB pin sırasını multimetreyle doğrula: 1 VBUS, 2 D−, 3 D+, 4 GND (sıra fotoğraftan çıkarıldı, henüz ölçülmedi)
- [ ] 1 (VBUS) ile GND arasında kısa devre olmadığını kontrol et
- [ ] 7-12 (GND), 8-13 (3.3V) ve 9-14 (5.0V) aynı hat mı, ölç
- [ ] CLK pad'i kopuk: CLK hattına bağlı via'yı bul
- [ ] MP (USB yarıkları) GND'ye bağlı mı, ölç
- [ ] Footprint'in 1:1 çıktısını al, kartı üstüne koyup karşılaştır (ölçüler fotoğraftan alındı, yaklaşık 0,2 mm kayabilir)

**Montaj**
- [ ] Kart kristalli yüzü alta gelecek şekilde düz oturuyor
- [ ] MP yarıkları üstten lehimlendi
- [ ] 1-9 numaralı pad'ler ana kartın arkasından, deliklerden lehimlendi
- [ ] 10 (CLK) ve 11 (DIO) telle bağlandı
- [ ] 12, 13 ve 14: ölçümde 7, 8 ve 9 ile aynı hat çıkmadıysa telle bağlandı
- [ ] SWD jumper'ları takıldı

**Montajdan sonra**
- [ ] Bağlantılar ve komşu pad'ler arası kısa devre kontrol edildi
- [ ] Bilgisayar ST-Link'i görüyor
- [ ] Bir STM32'ye bağlanıp program yüklenebiliyor

### Ne zaman bitmiş sayılır

Kart ana karta takılı hâldeyken bir STM32'yi sorunsuz programlıyor.

### Bağlı issue'lar

#10, #12, #14, #18, #22

### Öncelik

_No response_

---
issue: 25
replace_body: true
milestone: M1 revB şema
milestone_desc: Şema ve A1 ölçümü. Kapı: #25 (A1'in pad sırası ölçülmeden footprint kesinleşmez).
title: STLINK_V2_Mini: lehimlemeden önce test et ve pinleri ölç
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Sökülmüş ST-Link V2 klonu (30 × 15 mm, A1) ana karta doğrudan lehimlenecek. Lehimlendikten sonra sökmek zor olduğu için kart önce başka bir ST-Link ile denenir ve pinleri ölçülür. USB pad sırası fotoğraftan çıkarıldı. Ters VBUS modülü yakar, bu yüzden footprint ve şema (#14) bu ölçümden sonra kesinleşir. Montaj #26'da.

Dosyalar:
- Sembol: [`hardware/lib/rf_symbols.kicad_sym`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_symbols.kicad_sym) (`STLINK_V2_Mini`)
- Footprint: [`hardware/lib/rf_footprints.pretty/STLINK_V2_Mini.kicad_mod`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_footprints.pretty/STLINK_V2_Mini.kicad_mod)
- 3B model: [`hardware/lib/3dmodels/STLINK_V2_Mini.step`](https://github.com/efebasol/rf/blob/main/hardware/lib/3dmodels/STLINK_V2_Mini.step)

### Yapılacaklar

- [ ] Kartı başka bir ST-Link ile test et
- [ ] USB pin sırasını multimetreyle doğrula: 1 VBUS, 2 D−, 3 D+, 4 GND (sıra fotoğraftan çıkarıldı, henüz ölçülmedi)
- [ ] 1 (VBUS) ile GND arasında kısa devre olmadığını kontrol et
- [ ] 7-12 (GND), 8-13 (3.3V) ve 9-14 (5.0V) aynı hat mı, ölç
- [ ] CLK pad'i kopuk: CLK hattına bağlı via'yı bul
- [ ] MP (USB yarıkları) GND'ye bağlı mı, ölç
- [ ] Footprint'in 1:1 çıktısını al, kartı üstüne koyup karşılaştır (ölçüler fotoğraftan alındı, yaklaşık 0,2 mm kayabilir)

### Ne zaman bitmiş sayılır

A1 başka bir ST-Link ile çalışıyor, pinleri ölçüldü, footprint ve sembol ölçüme göre doğrulandı ya da düzeltildi.

### Bağlı issue'lar

#14, #20, #26

### Öncelik

Yüksek

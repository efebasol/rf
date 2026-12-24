---
issue: 25
title: "[M1-03] ST-Link modülünü doğrula"
milestone: M1 — Hardware Design
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Sökülmüş ST-Link V2 klonu (30 × 15 mm, A1) ana karta doğrudan lehimlenecek ve sonra sökmek zor. Bu yüzden modül önce başka bir ST-Link ile denenir, pinleri ölçülür, sembolü ve footprint'i buna göre doğrulanır. Montaj #26'da.

### Yapılacaklar

- [ ] Modülü başka bir ST-Link ile test et
- [x] USB pin sırasını multimetreyle doğrula. Sonuç: 1 GND, 2 D+ (PA12, 33. bacak), 3 D− (PA11, 32. bacak), 4 VBUS. Fotoğraftan çıkarılan sıra tersti, sembol düzeltildi.
- [ ] 4 (VBUS) ile 1 (GND) arasında kısa devre olmadığını kontrol et
- [x] 7-12 (GND), 8-13 (3.3V) ve 9-14 (5.0V) aynı hat mı, ölç. Sonuç: üçü de modülün içinde bağlı.
- [ ] CLK pad'i kopuk: CLK hattına bağlı via'yı bul
- [x] MP (USB yarıkları) GND'ye bağlı mı, ölç. Sonuç: bağlı değil, sadece mekanik.
- [ ] Footprint'in 1:1 çıktısını al, modülü üstüne koyup karşılaştır

### Kritik noktalar

- Ters VBUS modülü yakar. Geçerli olan ölçülmüş sıradır, eski fotoğraf sırasına dönülmez.
- Footprint ölçüleri fotoğraftan alındı, yaklaşık 0,2 mm kayabilir.

### Referanslar

- Sembol: [`rf_symbols.kicad_sym`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_symbols.kicad_sym) (`STLINK_V2_Mini`)
- Footprint: [`STLINK_V2_Mini.kicad_mod`](https://github.com/efebasol/rf/blob/main/hardware/lib/rf_footprints.pretty/STLINK_V2_Mini.kicad_mod)
- 3D model: [`STLINK_V2_Mini.step`](https://github.com/efebasol/rf/blob/main/hardware/lib/3dmodels/STLINK_V2_Mini.step)

### Kabul kriterleri

- A1 başka bir ST-Link ile çalışıyor.
- Bütün pinler ölçüldü, footprint ve sembol ölçümle aynı.

### Sonuçlar

Pin ölçümleri, kısa devre kontrolü ve 1:1 karşılaştırma sonucu.

_Kapatılırken doldurulacak_

### İlgili commit'ler

- 267abd8 revB: issue'lar şablona göre düzenlendi, ST-Link modülü (A1) eklendi
- 50380e9 STLINK_V2_Mini: USB pad sırası ölçüldü (1 GND, 2 D+, 3 D−, 4 VBUS), sembol düzeltildi (#25)
- 91140c2 STLINK_V2_Mini: footprint serigrafisi ölçüme göre, MP mekanik pad, sembolden SHIELD çıktı (#25)

### Bağlı issue'lar

#14, #26, #33

### Öncelik

Yüksek

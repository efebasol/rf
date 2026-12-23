---
issue: 25
replace_body: true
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
- [x] USB pin sırasını multimetreyle doğrula. Sonuç: 1 GND, 2 D+ (PA12, 33. bacak), 3 D− (PA11, 32. bacak), 4 VBUS. Fotoğraftan çıkarılan sıra tersti, sembol düzeltildi.
- [ ] 4 (VBUS) ile 1 (GND) arasında kısa devre olmadığını kontrol et
- [x] 7-12 (GND), 8-13 (3.3V) ve 9-14 (5.0V) aynı hat mı, ölç. Sonuç: üçü de modülün içinde bağlı.
- [ ] CLK pad'i kopuk: CLK hattına bağlı via'yı bul
- [x] MP (USB yarıkları) GND'ye bağlı mı, ölç. Sonuç: bağlı değil, sadece mekanik.
- [ ] Footprint'in 1:1 çıktısını al, kartı üstüne koyup karşılaştır (ölçüler fotoğraftan alındı, yaklaşık 0,2 mm kayabilir)

### Ne zaman bitmiş sayılır

A1 başka bir ST-Link ile çalışıyor, pinleri ölçüldü, footprint ve sembol ölçüme göre doğrulandı ya da düzeltildi.

### Ölçüm sonuçları

24 Aralık 2026, multimetre:
- USB pad sırası: 1 GND, 2 D+, 3 D−, 4 VBUS. Pad 2 PA12'ye (33. bacak), pad 3 PA11'e (32. bacak) gidiyor. Fotoğraftan çıkarılan sıra tersti.
- 7-12, 8-13 ve 9-14 modülün içinde birbirine bağlı.
- MP pad'leri GND'ye bağlı değil, sadece mekanik.

Henüz yapılmadı: başka bir ST-Link ile test, 4 (VBUS) ile 1 (GND) arası kısa devre kontrolü, CLK via'sı, 1:1 çıktı.

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

- 267abd8 revB: issue'lar şablona göre düzenlendi, ST-Link modülü (A1) eklendi
- 50380e9 STLINK_V2_Mini: USB pad sırası ölçüldü (1 GND, 2 D+, 3 D−, 4 VBUS), sembol düzeltildi (#25)
- 91140c2 STLINK_V2_Mini: footprint serigrafisi ölçüme göre, MP mekanik pad, sembolden SHIELD çıktı (#25)

### Bağlı issue'lar

#14, #20, #26

### Öncelik

Yüksek

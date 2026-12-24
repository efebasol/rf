---
issue: 14
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

STM32F103'ün çalışması için gereken her şeyi çizmek: dekuplaj, VDDA filtresi, iki kristal, BOOT ve RESET devresi. Yanında karta lehimlenecek ST-Link (A1) ve onu MCU'ya bağlayan jumper'lı 2×3 SWD header'ı var. Jumper'lar çıkarılınca A1 başka bir kartı programlayabilir ya da MCU'ya harici ST-Link bağlanabilir.

### Yapılacaklar

- [ ] Her VDD'ye 100 nF, toplamda bir 10 µF. VDDA'ya ferrit, 100 nF ve 1 µF.
- [ ] 8 MHz kristal (X1, 2 × 30 pF) ve 32,768 kHz kristal (X2, 2 × 4,7 pF)
- [ ] X1 ve X2'nin kullanımı ve yük kondansatörleri seçilen kristalin datasheet'iyle doğrulandı
- [ ] BOOT0 10 kΩ ile GND'ye, BOOT butonu 3V3'e. BOOT1 (PB2) 10 kΩ ile GND'ye.
- [ ] NRST: 10 kΩ pull-up, 100 nF, RESET butonu
- [ ] SWD: 2×3 header ve 2 jumper. Satırlar CLK, DIO, GND. Bir sütun A1'e, öbür sütun MCU'ya (PA14 SWCLK, PA13 SWDIO) gider.
- [ ] A1 (`rf_symbols:STLINK_V2_Mini`): 1 GND, 2 D+ → hub 9 (DP2), 3 D− → hub 8 (DM2), 4 VBUS → +5V, 7 ve 12 → GND, 10 CLK ve 11 DIO → SWD header'ın A1 tarafı. MP pad'leri sadece mekanik, bir yere bağlanmaz.
- [ ] A1'in 5 (RST) ve 6 (SWIM) pinleri boş. 3.3V (8, 13) ve 5.0V (9, 14) pinleri boş, kartın +3V3 hattına bağlanmaz.

### Kritik noktalar

- A1'in USB pad sırası #25'te ölçüldü, sembol buna göre.
- Harici ST-Link jumper'lar takılıyken bağlanmaz, iki ST-Link aynı hattı sürer.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Pin tablosu](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) · [Devboard · B3–B4](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf)

### Kabul kriterleri

- MCU çekirdeği, SWD header'ı, jumper'lar ve A1 şemada, listeyle aynı.
- ERC'de bu bloğa ait hata yok.

### Sonuçlar

ERC sonucu ve kristal hesabı.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#12, #25, #26, #33

### Öncelik

Yüksek

---
issue: 25
---
Footprint ve sembol ölçüme göre düzeltildi:

- `STLINK_V2_Mini` footprint'inde USB pad'lerinin yanındaki serigrafi yazıları ölçülen sıraya göre değişti: pad 1 GND, pad 2 D+, pad 3 D−, pad 4 VBUS.
- MP pad'leri numarasız mekanik pad oldu. Bir nete bağlanmıyorlar.
- Sembolden SHIELD (MP) pin'i kaldırıldı.

Şemada ve PCB'de bu parça kullanılıyorsa KiCad'de "Update Symbols from Library" ve PCB'de "Update Footprints from Library" yapılmalı.

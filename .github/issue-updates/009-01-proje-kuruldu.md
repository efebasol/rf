---
issue: 9
check: 1,2,3
---
revA dosyaları silindi, boş revB projesi kuruldu.

- Silinenler: revA şeması (`devboard.kicad_sch`, `lora_modules.kicad_sch`), PCB, `docs/pinmap.md` ve `production/revA`. Hepsi `devboard-revA` etiketinde duruyor. `hardware/lib`'e dokunulmadı.
- Yeni `devboard.kicad_sch` ve `devboard.kicad_pcb` boş. Başlık bloğu: "LoRa devboard", rev B, 23.12.2026.
- PCB'de 100 × 100 mm kart sınırı (Edge.Cuts) çizili, kart küçülürse daraltılır.
- Tasarım kuralları: hat ve boşluk en az 0,2 mm, via 0,6 / 0,3 mm.
- Net sınıfları: Default (0,2 mm), PWR (0,5 mm), RF (1,2 mm hat, 0,3 mm boşluk), USB (0,4 mm hat, 0,2 mm aralık). revA'ya özel net atamaları silindi, yeni netler çizilince atanacak.
- Ortak kütüphane tabloları (`sym-lib-table`, `fp-lib-table`) aynen kaldı.

Kalan madde (X1, X2 ve ortak parçaların kullanımı) şema çizilirken tamamlanacak.

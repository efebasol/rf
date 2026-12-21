---
issue: 4
check: 1,2,3,4
close: completed
---
Akım ölçüm dirençleri şemaya eklendi (`lora_modules.kicad_sch`).

- **RF1 (U4):** R5, 0Ω, `+3V3` ile modülün 3.3V pini arasında seri.
- **RF2 (U5):** R6, 0Ω, `+3V3` ile modülün 3.3V pini arasında seri.
- Dekuplaj kondansatörleri 0Ω'un modül tarafında: RF1'de C1/C2, RF2'de C7/C8. TX anındaki akım darbesi ölçümde görünecek.
- Direnç boyutu: 0603.

Kalan madde: 3V3_RF1/3V3_RF2 test noktaları #3 kapsamında eklenecek. Şu an bu netler isimsiz (`Net-(U4-3.3V)`, `Net-(U5-3.3V)`). Test noktalarını koyarken `3V3_RF1` / `3V3_RF2` diye etiketlemek pinmap ve TP listesiyle uyumlu olur.

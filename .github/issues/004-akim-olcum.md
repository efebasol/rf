---
title: Her LoRa modülü için 0Ω akım ölçüm noktası ekle
labels: tür: görev, alan: donanım, kart: devboard, rev: A
---
RF1 ve RF2'nin çektiği akımı ayrı ayrı ölçebilmek için her modülün 3V3 beslemesine seri bir 0Ω direnç konacak.

```
3V3 ──[R 0Ω]── 3V3_RFx ── Ra-01SH VCC
```

Ölçerken direnç sökülür, yerine ampermetre bağlanır.

## Yapılacaklar
- [ ] RF1 beslemesine seri 0Ω
- [ ] RF2 beslemesine seri 0Ω
- [ ] Modülün dekuplaj kondansatörleri 0Ω'un modül tarafında kalmalı. Aksi hâlde TX anındaki akım darbesi kondansatörden gelir ve ölçümde görünmez.
- [ ] Direnç boyutu seçilecek (kolay sökülüp takılabilmesi için)
- [ ] 3V3_RF1 / 3V3_RF2 test noktaları (#3)

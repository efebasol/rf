---
title: Boşta kalan MCU pinleri için pin header ekle
labels: tür: görev, alan: donanım, kart: devboard, rev: A
---
Kart dizildikten sonra kullanılmayan MCU pinleri bir pin header'a çıkarılacak. İleride sensör ya da başka bir modül eklemek için kullanılır.

## Yapılacaklar
- [ ] Layout bitince `pinmap.md`'deki serbest pin listesinden kullanılmayanları belirle
- [ ] Header'a 3V3 ve GND de ekle
- [ ] Header'daki pinleri `pinmap.md`'ye yaz

Boş pinler ancak kart dizildikten sonra belli olacağı için bu iş #1'den sonra yapılır.

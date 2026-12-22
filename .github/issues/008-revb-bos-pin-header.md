---
title: "revB: Boşta kalan MCU pinleri için pin header ekle"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
#5'in devamı. revA'da kart küçük tutulmaya çalışıldığı için header'a yer kalmadı. Yolların yoğunluğu yüzünden boş pinleri header'a çekmek de pek mümkün değildi.

Boş pinler artık belli: PA0, PA1, PA2, PA3, PB10 (`pinmap.md`).

## Yapılacaklar
- [ ] Bu 5 pin + 3V3 + GND'yi bir header'a çıkar
- [ ] Header pinlerini `pinmap.md`'ye yaz

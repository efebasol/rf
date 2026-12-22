---
title: "revB: CH340N ve USB-C'yi dizgiye ekle"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
---
U2 (CH340N) ve J4 (USB-C) stokta olmadığı için revA'da dizilemeyebilir. Dizilemezse revA'da USB üzerinden besleme, USART1 log ve UART bootloader olmaz, kart SWD (J3) ile programlanır.

## Yapılacaklar
- [ ] revA dizgisinde U2 ve J4'ün dizilip dizilmediğini not et
- [ ] Dizilmediyse revB için stok durumunu kontrol et, yoksa muadil seç
- [ ] revB BOM'unda ikisinin de dizilecek olarak çıktığını kontrol et
- [ ] USB besleme, log ve UART bootloader'ı test et

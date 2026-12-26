---
issue: 15
check: all
close: completed
---

Kabul kriterleri sağlandı. SMA konnektörünün MPN ve footprint doğrulaması #33'te yapılacak. ESD yeri (D2, D3) ve 47 µF yeri (C23, C25) ilk kartta takılmaz.

### Sonuçlar

ERC: 0 hata (KiCad 10, PR #52). Netlist'ten alınan pinler [pin tablosuyla](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) aynı:

| Sinyal | Ra-01SH | RF1 (U6) | RF2 (U8) |
|---|---|---|---|
| SCK | 12 | PA5 | PB13 |
| MISO | 13 | PA6 | PB14 |
| MOSI | 14 | PA7 | PB15 |
| NSS | 15 | PA4 | PB12 |
| BUSY | 10 | PB0 | PB11 |
| DIO1 | 6 | PB1 | PB10 |
| RST | 4 | PA0 | PA8 |

Modülün 5, 7, 8 ve 11 numaralı pinleri boş.

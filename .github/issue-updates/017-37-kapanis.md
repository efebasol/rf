---
issue: 17
check: all
close: completed
---

Kabul kriteri sağlandı. JP1 ve JP2 şemada tek 2×2 header'da (J8) duruyor, elektriksel olarak iki ayrı jumper. Harici direnç yok, PB8 ve PB9 için yazılımda dahili pull-up açılacak.

### Sonuçlar

Şemadan alınan netlist (KiCad 10) [pin tablosuyla](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) karşılaştırıldı. ERC: 0 hata.

| Kontrol | Sonuç |
|---|---|
| `python3 tools/pinmap.py --check` | Başarılı |
| 48 MCU pini | 48'i de tabloyla aynı |
| RF1 DIO1, RF2 DIO1, kullanıcı butonu | PB1, PB10, PB5: numaralar farklı |
| JP1 (PB8) | J8 pin 1, karşısı (pin 2) GND |
| JP2 (PB9) | J8 pin 3, karşısı (pin 4) GND |

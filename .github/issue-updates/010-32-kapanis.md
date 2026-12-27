---
issue: 10
check: all
close: completed
---

Kabul kriterleri sağlandı. Efe mimariyi onayladı ve işin kapatılmasını istedi.

### Sonuçlar

Karar listesi çizim, B9 ve `main`'deki şemanın netlist'i ile karşılaştırıldı (27.12.2026, KiCad 10, ERC 0 hata). Mimariyle çelişen madde yok.

| Karar | Çizim | Şema |
|---|---|---|
| Tek STM32F103C8T6, iki Ra-01SH | B1 | U3 · U6, U8 |
| Tek USB-C, FE1.1S hub ile CH340N ve A1 | B1, B3 | J2 · U1 · port 1 U2, port 2 A1 |
| SWDIO ve SWCLK iki jumper üzerinden | B3 | J1 |
| Log USART1 üzerinden CH340N | B3, B9 | PA9 → RXD, PA10 ← TXD |
| MCU'nun kendi USB'si kullanılmaz | B4, B6 | PA11 ve PA12 LED'lere bağlı |
| RS485 devresi, pil, şarj ve harici PA yok | B6, B9 | Yalnız RS485 modülü için header (J9) |
| Hub çalışmazsa atlama | B3, B9 | R7, R8 (boş bırakılacak) |
| A1 bozulursa ya da CLK teli koparsa | B9 | J1'den harici SWD ya da UART ile yükleme |
| En fazla 100 × 100 mm, 2 katman, modüller ve konnektörler üstte | B1, B7 | PCB çizilince #18 ve #19'da uygulanacak |
| İlk montaj tek kart | Mimari A2 | #21 |

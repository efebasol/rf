# devboard — Pin Haritası

MCU: STM32F103C8T6 (LQFP48)
Radyolar: 2 × Ai-Thinker Ra-01SH (SX1262, 868 MHz)

> Bu dosya şemayla birlikte güncellenecek. Şemada bir pin değişirse önce burayı düzelt.

**Yerleşim planı:** RF1 sol üst, RF2 sağ üst. MCU 90° saat yönünün tersine döndürülmüş (pin 1 sol altta).
Böylece RF1'in SPI'ı (38–41) sol üste, RF2'nin SPI'ı (25–28) sağ üste bakıyor.

---

## RF1 → SPI1 (REMAP)

| Sinyal | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| RF1_SCK  | PB3  | 39 | SPI1 remap — JTAG kapatılmalı |
| RF1_MISO | PB4  | 40 | SPI1 remap — JTAG kapatılmalı |
| RF1_MOSI | PB5  | 41 | SPI1 remap |
| RF1_NSS  | PA15 | 38 | GPIO çıkış (yazılımla sürülür), 10k pull-up var |
| RF1_RXEN | PB6  | 42 | GPIO çıkış |
| RF1_BUSY | PB7  | 43 | GPIO giriş (EXTI7) |
| RF1_RST  | PB8  | 45 | GPIO çıkış, aktif LOW |
| RF1_DIO1 | PB9  | 46 | GPIO giriş, IRQ (EXTI9) |
| RF1_TXEN | PA12 | 33 | GPIO çıkış |
| RF1_DIO2 | PA11 | 32 | GPIO giriş |
| RF1_DIO3 | PA8  | 29 | GPIO giriş |

## RF2 → SPI2

| Sinyal | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| RF2_NSS  | PB12 | 25 | GPIO çıkış (yazılımla sürülür), 10k pull-up var |
| RF2_SCK  | PB13 | 26 | SPI2 |
| RF2_MISO | PB14 | 27 | SPI2 |
| RF2_MOSI | PB15 | 28 | SPI2 |
| RF2_BUSY | PB11 | 22 | GPIO giriş (EXTI11) |
| RF2_RXEN | PB10 | 21 | GPIO çıkış |
| RF2_DIO1 | PB1  | 19 | GPIO giriş, IRQ (EXTI1) |
| RF2_RST  | PB0  | 18 | GPIO çıkış, aktif LOW |
| RF2_TXEN | PA7  | 17 | GPIO çıkış |
| RF2_DIO2 | PA6  | 16 | GPIO giriş |
| RF2_DIO3 | PA5  | 15 | GPIO giriş |

**EXTI kontrolü:** DIO1 → EXTI9 (RF1) / EXTI1 (RF2), BUSY → EXTI7 (RF1) / EXTI11 (RF2). Hepsi farklı hat, çakışma yok.

**Boşta kalan pinler:** PA0, PA1, PA2, PA3, PA4

## Sistem pinleri

| İşlev | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| HSE 8 MHz       | OSC_IN / OSC_OUT (PD0/PD1) | 5 / 6 | YXC 8 MHz, CL 20 pF, load C = 30 pF |
| LSE 32.768 kHz  | PC14 / PC15 | 3 / 4 | Raltron R38, CL 6 pF, load C = 4.7 pF |
| NRST            | NRST | 7  | 10k pull-up + 100 nF + RESET butonu |
| BOOT0           | BOOT0 | 44 | 10k pull-down + BOOT butonu (3V3'e) |
| BOOT1           | PB2  | 20 | 10k pull-down |
| SWDIO           | PA13 | 34 | SWD header J3 pin 6 |
| SWCLK           | PA14 | 37 | SWD header J3 pin 2 |
| USART1_TX       | PA9  | 30 | → CH340N RXD (USB-C üzerinden log) |
| USART1_RX       | PA10 | 31 | ← CH340N TXD |
| LED             | PC13 | 2  | Aktif LOW (0 = yanar), 5.1k seri |

## SWD header (J3)

2×3, 2.54 mm pin header — sembol `Conn_02x03_Counter_Clockwise`, footprint `rf_footprints:PinHeader_2x03_P2.54mm_Vertical_CCW` (pad numaraları sembolle aynı: 1-2-3 sol sütun yukarıdan aşağı, 4-5-6 sağ sütun aşağıdan yukarı).

| Pin | Sinyal |
|---|---|
| 1 | +3V3 |
| 2 | SWCLK (PA14) |
| 3 | GND |
| 4 | GND |
| 5 | NRST |
| 6 | SWDIO (PA13) |

```
 ┌──────────┬──────────┐
 │ 1  +3V3  │ 6  SWDIO │
 ├──────────┼──────────┤
 │ 2  SWCLK │ 5  NRST  │
 ├──────────┼──────────┤
 │ 3  GND   │ 4  GND   │
 └──────────┴──────────┘
```

> ST-Link bağlarken USB-C takılıysa pin 1'e (+3V3) kablo takma.

## Güç

| Hat | Kaynak |
|---|---|
| +5V  | USB-C VBUS |
| +3V3 | LDL1117S33R (SOT-223), giriş/çıkış 10 µF |
| VDDA | +3V3 → ferrite → 100 nF + 1 µF |
| VBAT | +3V3'e bağlı (pil yok), 100 nF |

---

## Firmware notları

1. **JTAG'ı kapat, SWD'yi açık bırak.** RF1 SPI'ı PB3/PB4/PA15 kullanıyor, bunlar reset'te JTAG pinleri.
   ```c
   __HAL_RCC_AFIO_CLK_ENABLE();
   __HAL_AFIO_REMAP_SWJ_NOJTAG();     // JTAG kapalı, SWD açık
   __HAL_AFIO_REMAP_SPI1_ENABLE();    // SPI1 -> PB3/PB4/PB5
   ```
   **Asla** SWJ_DISABLE kullanma — SWD de kapanır (kurtarma: "connect under reset").
2. **I2C1 kullanma (errata).** SPI1 remap + I2C1 çakışıyor. Sensör gerekirse **I2C2 (PB10/PB11)**.
3. **NSS yazılımla sürülür:** NSS LOW → komut + veri → NSS HIGH.
4. **Her SPI komutundan önce BUSY'nin LOW olmasını bekle.**
5. **LED ters mantık:** `GPIO_PIN_RESET` → yanar.
6. **Saat:** HSE 8 MHz × PLL 9 = 72 MHz. LSE'yi RTC için aç.
7. **UART bootloader ile kurtarma:** BOOT basılı → RESET bas-bırak → BOOT bırak → STM32CubeProgrammer (UART, USART1).
8. **ST-Link bağlarken:** USB-C takılıysa 3.3V kablosunu bağlama.

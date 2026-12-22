# devboard — Pin Haritası

MCU: STM32F103C8T6 (LQFP48)
Radyolar: 2 × Ai-Thinker Ra-01SH (SX1262, 868 MHz). RF1 = U4, RF2 = U5 (lora_modules.kicad_sch)

> Bu dosya şemayla birlikte güncellenecek. Şemada bir pin değişirse önce burayı düzelt.

**Yerleşim planı:** RF1 sol üst, RF2 sağ üst. MCU 90° saat yönünün tersine döndürülmüş (pin 1 sol altta).
Böylece RF1'in SPI'ı (38–41) sol üste, RF2'nin SPI'ı (25–28) sağ üste bakıyor.

---

## Pin atama kuralı

Bu kartta pinler iki gruba ayrılır:

- **Sabit:** Donanım gereği belli bir pine bağlı olması gerekenler (SPI, interrupt, kristal, SWD, bootloader UART, LED). Aşağıdaki tablolarda pini yazılı.
- **Serbest:** Düz GPIO (NSS, RST, RXEN, TXEN, DIO2, DIO3). Pinleri kart yerleşimine göre, yolu en kolay olan pin seçilerek 22 Aralık 2026'da atandı. Yol çizerken gerekirse kendi aralarında yer değiştirebilirler.

## RF1 (U4) → SPI1 (REMAP)

| Sinyal | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| RF1_SCK  | PB3  | 39 | SPI1 remap, JTAG kapatılmalı |
| RF1_MISO | PB4  | 40 | SPI1 remap, JTAG kapatılmalı |
| RF1_MOSI | PB5  | 41 | SPI1 remap |
| RF1_BUSY | PB7  | 43 | Giriş, interrupt (EXTI7) |
| RF1_DIO1 | PB9  | 46 | Giriş, interrupt (EXTI9) |
| RF1_NSS  | PA11 | 32 | GPIO çıkış, yazılımla sürülür, 10k pull-up |
| RF1_RST  | PA12 | 33 | GPIO çıkış, aktif LOW |
| RF1_RXEN | PA8  | 29 | GPIO çıkış |
| RF1_TXEN | PB8  | 45 | GPIO çıkış |
| RF1_DIO2 | PA15 | 38 | GPIO giriş (PA15 reset'te JTDI, JTAG kapatılmalı) |
| RF1_DIO3 | PB6  | 42 | GPIO giriş |

## RF2 (U5) → SPI2

| Sinyal | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| RF2_SCK  | PB13 | 26 | SPI2 |
| RF2_MISO | PB14 | 27 | SPI2 |
| RF2_MOSI | PB15 | 28 | SPI2 |
| RF2_BUSY | PB11 | 22 | Giriş, interrupt (EXTI11) |
| RF2_DIO1 | PB1  | 19 | Giriş, interrupt (EXTI1) |
| RF2_NSS  | PB0  | 18 | GPIO çıkış, yazılımla sürülür, 10k pull-up |
| RF2_RST  | PA6  | 16 | GPIO çıkış, aktif LOW |
| RF2_RXEN | PB12 | 25 | GPIO çıkış |
| RF2_TXEN | PA7  | 17 | GPIO çıkış |
| RF2_DIO2 | PA5  | 15 | GPIO giriş |
| RF2_DIO3 | PA4  | 14 | GPIO giriş |

**EXTI kontrolü:** Interrupt hatları EXTI1, EXTI7, EXTI9 ve EXTI11. STM32F103'te aynı numaralı pinler (ör. PA7 ve PB7) aynı EXTI hattını paylaşır. DIO2 ve DIO3 hatları 15, 6, 5 ve 4 numaralı EXTI'lere denk geliyor, bunlarla da çakışma yok. İleride interrupt olarak kullanılabilirler.

**Boşta kalan pinler (5):**

| MCU pini | LQFP48 pin | Not |
|---|---|---|
| PA0  | 10 | Analog giriş (ADC) |
| PA1  | 11 | Analog giriş (ADC). EXTI1 RF2_DIO1'de, interrupt olarak kullanma |
| PA2  | 12 | Analog giriş (ADC) ya da USART2_TX |
| PA3  | 13 | Analog giriş (ADC) ya da USART2_RX |
| PB10 | 21 | I2C2_SCL. I2C2_SDA (PB11) RF2_BUSY'de olduğu için I2C2 bu kartta kullanılamaz |

## Sistem pinleri

| İşlev | MCU pini | LQFP48 pin | Not |
|---|---|---|---|
| HSE 8 MHz       | OSC_IN / OSC_OUT (PD0/PD1) | 5 / 6 | X1, YXC X50328MSB2GI (LCSC C115962), CL 20 pF, load C = 30 pF (C16, C17) |
| LSE 32.768 kHz  | PC14 / PC15 | 3 / 4 | X2, alınacak parça Raltron R38-32.768-6-EXT-5PPM (Özdisan 402688). Sembol/footprint LCSC muadili TROQ RNB32768118 (C19173168). CL 6 pF, load C = 4.7 pF (C18, C19) |
| NRST            | NRST | 7  | 10k pull-up + 100 nF + RESET butonu |
| BOOT0           | BOOT0 | 44 | 10k pull-down + BOOT butonu (3V3'e) |
| BOOT1           | PB2  | 20 | 10k pull-down |
| SWDIO           | PA13 | 34 | SWD header J3 pin 6 |
| SWCLK           | PA14 | 37 | SWD header J3 pin 2 |
| USART1_TX       | PA9  | 30 | → CH340N RXD (USB-C üzerinden log) |
| USART1_RX       | PA10 | 31 | ← CH340N TXD |
| LED             | PC13 | 2  | Aktif LOW (0 = yanar), 1k seri (R12) |

X2'nin LCSC alanında muadilin kodu, "Özdisan" alanında alınacak parçanın kodu var. Siparişte Özdisan alanına bak.

## SWD header (J3)

2×3, 2.54 mm pin header. Sembol `Conn_02x03_Counter_Clockwise`, footprint `Connector_PinHeader_2.54mm:PinHeader_2x03_P2.54mm_Vertical`. Aşağıdaki diyagram şemadaki sembolü gösterir. Kartta pad'ler 1-2 / 3-4 / 5-6 diye sıralı, kabloyu pin numarasına göre tak.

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
| +3V3 | LDL1117S33R (SOT-223), giriş/çıkış 10 µF. Ana hat: R5, R6, NT1 ve NSS pull-up'ları (R1, R4) |
| RF1_3V3 | +3V3 → R5 (0 Ω) → C1, C2 → U4 |
| RF2_3V3 | +3V3 → R6 (0 Ω) → C7, C8 → U5 |
| +3V3D | +3V3 → NT1 (net tie) → MCU, CH340N, J3 pin 1, LED, NRST pull-up'ı ve BOOT butonu |
| VDDA | +3V3D → ferrite (FB1) → 100 nF + 1 µF |
| VBAT | +3V3D'ye bağlı (pil yok), 100 nF |

+3V3 ve +3V3D elektriksel olarak aynı hat. NT1, KiCad'de farklı hat kalınlığı (net class) verebilmek için ikisini ayrı net gösterir.

---

## Firmware notları

1. **JTAG'ı kapat, SWD'yi açık bırak.** RF1 SPI'ı PB3/PB4'ü kullanıyor, bu pinler reset'te JTAG pini (JTDO, NJTRST). RF1_DIO2'nin bağlı olduğu PA15 (JTDI) de ancak bu ayardan sonra GPIO olur.
   ```c
   __HAL_RCC_AFIO_CLK_ENABLE();
   __HAL_AFIO_REMAP_SWJ_NOJTAG();     // JTAG kapalı, SWD açık
   __HAL_AFIO_REMAP_SPI1_ENABLE();    // SPI1 -> PB3/PB4/PB5
   ```
   **Asla** SWJ_DISABLE kullanma — SWD de kapanır (kurtarma: "connect under reset").
2. **I2C1 kullanma (errata).** SPI1 remap + I2C1 çakışıyor. I2C2 de kullanılamıyor, PB11 RF2_BUSY'de. Sensör gerekirse boştaki iki pinde (ör. PA2/PA3) yazılımsal I2C kullan.
3. **NSS yazılımla sürülür:** NSS LOW → komut + veri → NSS HIGH.
4. **Her SPI komutundan önce BUSY'nin LOW olmasını bekle.**
5. **LED ters mantık:** `HAL_GPIO_WritePin(GPIOC, GPIO_PIN_13, GPIO_PIN_RESET)` → yanar.
6. **Saat:** HSE 8 MHz × PLL 9 = 72 MHz. LSE'yi RTC için aç.
7. **UART bootloader ile kurtarma:** BOOT basılı → RESET bas-bırak → BOOT bırak → STM32CubeProgrammer (UART, USART1).
8. **ST-Link bağlarken:** USB-C takılıysa 3.3V kablosunu bağlama.

| revB | Kaynak |
|---|---|
| STM32 ve RF | [Pin tablosu](pinmap.md) · [Şema PDF](revb-devboard-semalar.pdf) |
| [Excalidraw](../../../docs/architecture.excalidraw) | B1 kart · B2 besleme · B3 USB · B4 MCU · B5 radyo · B6 header · B7 PCB · B8 üretim |
| Testler | H1 ilk çalıştırma · H2 kabul · H3 performans |
| Üretim | [Son kontrol #20](https://github.com/efebasol/rf/issues/20) · [Sipariş #21](https://github.com/efebasol/rf/issues/21) |

| Şema ayrıntısı | Değer veya koşul |
|---|---|
| X1 / X2 | 8 MHz · 2 × 30 pF / 32,768 kHz · 2 × 4,7 pF |
| Y1 · FE1.1S | 12 MHz · CL 16–20 pF · ±50 ppm maks. · ESR ≤ 50 Ω · dahili yük kapasiteleri |
| Y2 · CH340G | 12 MHz · 2 × 22 pF |
| FE1.1S Rev. B | 12, 13 ve 28 kullanılmıyor · 12 ve 28 kondansatörleri boş |
| A1 USB · 24.12.2026 ölçümü | 1 GND · 2 D+ (PA12) · 3 D− (PA11) · 4 VBUS · [#25](https://github.com/efebasol/rf/issues/25) |
| A1 boş uçlar | MP · 5 RST · 6 SWIM · 8/13 3V3 · 9/14 5V |
| BOOT0 / NRST | 10 kΩ pull-down / 10 kΩ pull-up + 100 nF |
| LED · durum, RF1, RF2 | Active-low · 1 kΩ |
| JP1 / JP2 | Dahili pull-up · açık 0 · GND’ye takılı 1 · GPIO düşük |
| USART1 | 921600 baud · TX DMA · HardFault sırasında DMA kapalı |
| SPI1 / SPI2 | PCLK2 72 MHz / 8 · PCLK1 36 MHz / 4 · DMA kapalı |
| Debug | ST-LINK (OpenOCD) · Software system reset · klon firmware güncellemesi yok |
| RS485 | 3,3 V modül · PA3 için 5 V kullanılmaz |
| RF / USB ön hesabı | 50 Ω / 90 Ω · 1,51 mm FR-4 · εr 4,5 · 35 µm bakır · lehim maskesi · [stackup #19](https://github.com/efebasol/rf/issues/19) |

| Arıza | Alternatif |
|---|---|
| Hub | B3 bypass · CH340G ile UART yükleme ve log · harici SWD |
| A1 / CLK | Jumper’lar açık · harici SWD veya BOOT + RESET ile UART |
| MCU ID okunamıyor | Besleme ve SWD kontrolü · tek başına sahte çip kanıtı sayılmaz |
| Farklı A1 klonu | VBUS ve USB pad sırası yeniden ölçülür |

| Test koşulu | Sınır |
|---|---|
| Masa testi | −9 dBm · önce alıcı girişini doğrula · anten veya uygun yük zorunlu |
| SX1262 RX | Önerilen üst sınır 0 dBm · mutlak sınır +10 dBm |
| 22 dBm | Yalnız ayrı ve uzak kartlar · alıcı girişi doğrulanmış düzenek · gönderen kartta RF2 için 50 Ω yük |
| Harici ST-Link | SWD jumper’ları çıkarılmış · klon pin sırası kontrol edilmiş |

| Kaynak | Başvuru |
|---|---|
| [Ra-01SH veri sayfası V1.1](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf) | pinler s. 11, iç şema s. 12, tasarım önerileri s. 13 ve sonrası |
| [SX1261/2 veri sayfası](https://cdn.sparkfun.com/assets/6/b/5/1/4/SX1262_datasheet.pdf) | RF giriş sınırları, DIO2'nin durumu |
| [FE1.1s veri sayfası](https://cdn-shop.adafruit.com/product-files/2991/FE1.1s%20Data%20Sheet%20%28Rev.%201.0%29.pdf) ve [Rev. B](https://static.chipdip.ru/lib/877/DOC030877898.pdf) | pinler, kristal, 12, 13 ve 28 numaralı pinlerdeki değişiklik |
| [Waveshare USB HUB HAT (B) şeması](https://files.waveshare.com/upload/5/5c/USB_HUB_HAT_%28B%29_SchDoc.pdf) | FE1.1S'in çevresindeki parçalar bu karttan alındı |
| [CH340 veri sayfası](https://mikrocontroller.net/attachment/528524/CH340DS1.PDF) | V3 ve kristal bağlantısı |
| [STM32F103C8](https://www.st.com/en/product/stm32f103c8.html) | Stop modu akımı |

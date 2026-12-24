# LoRa devboard revB

Tek kartta iki Ra-01SH arasında P2P protokolünü geliştirip doğruluyoruz.

[Şemalar](revb-devboard-semalar.pdf) · [Mimari](../../../docs/architecture.excalidraw) · [Sıradaki iş](https://github.com/efebasol/rf/issues?q=is%3Aissue+is%3Aopen+label%3Anext)

## 1. Kararlar

| Blok | Karar |
|---|---|
| PCB | JLCPCB standartları, 2 katman, en fazla 100 × 100 mm. MCU, modüller ve konnektörler üstte. |
| Kontrol | Tek STM32F103C8T6 iki radyoyu yönetir. |
| USB | Tek USB-C üzerinden güç, log ve debug. FE1.1S hub, CH340G ve A1'e bağlanır. |
| Log | USART1 → CH340G → bilgisayar. RTT ve MCU USB kullanılmaz. |
| Debug | A1 hazır klon ST-Link V2 modülüdür. Kasası ve USB fişi çıkarılarak karta lehimlenir. SWDIO ve SWCLK jumper ile ayrılır. |
| Montaj | 5 boş PCB, ilk etapta 1 kart dizilir. İkinci kart ihtiyaç ve bütçeye bağlıdır. |

### Riskler ve B planı

| Risk | Önlem |
|---|---|
| Hub çalışmaz | 0 Ω köprülerle atlanır, log ve kod yükleme CH340G'den devam eder. A1'in USB fişi söküldüğü için bilgisayara takılamaz, debug için SWD header'ına harici ST-Link bağlarsın. |
| A1'in USB pad sırası footprint'ten farklı çıkar | 24 Aralık'ta ölçüldü, footprint aynı. Başka bir klon kullanılırsa yeniden ölçülür, ters VBUS modülü yakar. |
| CubeIDE klon ST-Link'i kabul etmez | Debug ayarında "ST-LINK (OpenOCD)" seçilir. Klonun firmware'i hiç güncellenmez. |
| A1 bozulur ya da CLK teli kopar | Jumper'ları çıkar, MCU tarafına harici ST-Link tak. Kod CH340G üzerinden de yüklenir: BOOT basılıyken RESET'e bas, STM32CubeProgrammer'da UART'ı seç. |
| MCU kimliği okunamaz | Beslemeyi ve SWD bağlantısını kontrol et. Tek başına bağlantı hatası çipin sahte olduğunu göstermez. |
| İki anten birbirini bastırır | SMA'lar kartın iki ucunda durur, masada güç -9 dBm'de kalır. |
| Gümrük masrafı beklenenden yüksek çıkar | Sipariş vermeden önce sorulur (7. bölüm). |

## 2. Donanım blokları

| Blok | Parça | Nasıl olacak |
|---|---|---|
| USB girişi | USB-C 16 pin, USBLC6-2SC6, F1 | CC1 ve CC2'ye ayrı ayrı 5,1 kΩ. ESD konnektörün dibinde. F1, 0,75 A tutma akımlı resetlenebilir sigorta. |
| Hub | FE1.1S, Y1 12 MHz | Bütün pinleri 4. bölümde. |
| Log | CH340G, Y2 12 MHz, 2 × 22 pF | +3V3'ten beslenir. |
| ST-Link | A1, `rf_footprints:STLINK_V2_Mini` | Sökülmüş klon kartı. Kristalli yüz alta gelir, altında pencere var. Pinleri 4. bölümde. |
| SWD | 2×3 header, 2 jumper | Satırlar CLK, DIO, GND. Bir sütun A1, öbür sütun MCU. Jumper'lar takılıyken A1 bu kartı programlar. Çıkarınca A1 ile başka bir kartı programlarsın ya da MCU'ya harici ST-Link bağlarsın. |
| MCU | STM32F103C8T6, 8 MHz ve 32,768 kHz kristal | Her VDD'ye 100 nF, toplamda bir 10 µF. VDDA'ya ferrit, 100 nF ve 1 µF. |
| Besleme | [LDL1117S33R](https://www.st.com/en/power-management/ldl1117.html) | Girişe ve çıkışa 10 µF. |
| Radyolar | 2 × [Ra-01SH](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf) | Her birine 10 µF ve 100 nF, yanına 47 µF için boş yer. Besleme hattına akım ölçmek için jumper. NSS'e 10 kΩ pull-up. SCK, MOSI ve MISO'ya 33 Ω seri direnç. |
| RF çıkışı | 2 × SMA | Pi ağı: seri 0 Ω takılı, paraleller boş. Antene 0,5 pF altı ESD diyodu için boş yer. |
| Radyo ölçüm header'ı | 2 × 1×8 header | SCK, MISO, MOSI, NSS, BUSY, DIO1, RST, GND. Mantık analizörü doğrudan takılır. |
| Debug pinleri | 1×4 header | PA15, PB3, PB4, GND. Gönderme ve alma anlarını osiloskopta bu pinlerden görürsün. |
| Düzen seçimi | 2 jumper | PB8 ve PB9. Kartın hangi rolde çalışacağını kodu değiştirmeden seçer (6. bölüm). |
| Modbus denemesi | 1×5 header | 3V3, GND, DE, TX, RX. 3,3 V ile çalışan hazır bir RS485 modülü takılır. 5 V'luk modül takma, PA3 5 V'a dayanmaz. |
| Sensör veya ekran | 1×4 header | GND, 3V3, SCL, SDA. 4,7 kΩ pull-up yerleri. |
| LED | 4 adet | Güç, durum, RF1, RF2. |
| Buton | 3 adet | RESET, BOOT, kullanıcı. |
| Test noktaları | | 5V, 3V3, hub 3,3 V, RF1 3V3, RF2 3V3, en az dört GND. |
| Mekanik | 4 × M3 delik | Köşelerde. Alt yüzde parça varsa 10 mm distans. |

F1 için hesap: iki radyo aynı anda 22 dBm'de gönderirse kart yaklaşık 450 mA çeker, masada -9 dBm'de 200 mA civarında kalır. İkisi de tahmin, ilk kartta ölç.

## 3. STM32 pin haritası

Radyo pinleri yolları kısa tutmak için toplandı. RF1 10 ve 14-19, RF2 21-22 ve 25-29 numaralı bacaklarda.

### Radyolar

| Sinyal | Modül pini | RF1 (SPI1) | Bacak | RF2 (SPI2) | Bacak |
|---|---|---|---|---|---|
| SCK | 12 | PA5 | 15 | PB13 | 26 |
| MISO | 13 | PA6 | 16 | PB14 | 27 |
| MOSI | 14 | PA7 | 17 | PB15 | 28 |
| NSS | 15 | PA4 | 14 | PB12 | 25 |
| RST | 4 | PA0 | 10 | PA8 | 29 |
| BUSY | 10 | PB0 | 18 | PB11 | 22 |
| DIO1 | 6 | PB1 (EXTI1) | 19 | PB10 (EXTI10) | 21 |

NSS, BUSY, RST ve DIO1 sıradan GPIO. Çizerken yol zorlaşırsa birbirleriyle yer değiştirebilirsin. Tek kural: iki DIO1 ile kullanıcı butonunun pin numaraları birbirinden farklı kalsın (şimdi 1, 10 ve 5), yoksa kesmeleri çakışır.

Modülün 5 (TXEN), 7 (DIO2), 8 (DIO3) ve 11 (RXEN) numaralı pinleri **hiçbir yere bağlanmaz**. TXEN modülün içinde DIO2'ye bağlı, anten anahtarını SX1262 kendisi çevirir. 1 numara RF hattı, 3 numara 3,3 V, 2, 9 ve 16 numaralar GND.

### Diğer pinler

| Görev | Pin | Bacak | Not |
|---|---|---|---|
| Log TX | PA9 | 30 | CH340G 3 (RXD) |
| Log RX | PA10 | 31 | CH340G 2 (TXD) |
| SWDIO | PA13 | 34 | SWD header |
| SWCLK | PA14 | 37 | SWD header |
| RS485 DE | PA1 | 11 | Modbus header |
| RS485 TX | PA2 | 12 | USART2 |
| RS485 RX | PA3 | 13 | USART2 |
| I2C SCL | PB6 | 42 | I2C1 |
| I2C SDA | PB7 | 43 | I2C1 |
| Debug 1 | PA15 | 38 | JTAG kapatılınca GPIO olur |
| Debug 2 | PB3 | 39 | JTAG kapatılınca GPIO olur |
| Debug 3 | PB4 | 40 | JTAG kapatılınca GPIO olur |
| Jumper JP1 | PB8 | 45 | Dâhilî pull-up, jumper GND'ye çeker |
| Jumper JP2 | PB9 | 46 | Dâhilî pull-up, jumper GND'ye çeker |
| Kullanıcı butonu | PB5 | 41 | Dâhilî pull-up, EXTI5 |
| Durum LED'i | PC13 | 2 | 0 yazınca yanar, 1 kΩ |
| RF1 LED'i | PA11 | 32 | 0 yazınca yanar, 1 kΩ |
| RF2 LED'i | PA12 | 33 | 0 yazınca yanar, 1 kΩ |
| BOOT1 | PB2 | 20 | 10 kΩ ile GND |
| BOOT0 | BOOT0 | 44 | 10 kΩ ile GND, BOOT butonu 3V3'e |
| NRST | NRST | 7 | 10 kΩ pull-up, 100 nF, RESET butonu |
| 8 MHz kristal | PD0, PD1 | 5, 6 | X1 ve 2 × 30 pF |
| 32,768 kHz kristal | PC14, PC15 | 3, 4 | X2 ve 2 × 4,7 pF |

Besleme bacakları: VBAT 1, VDD 24, 36 ve 48, VDDA 9, VSS 23, 35 ve 47, VSSA 8. Boşta GPIO kalmadı.

## 4. Hub, CH340G ve USB bağlantıları

### FE1.1S

KiCad sembolü `Interface_USB:FE1.1s`, footprint `SSOP-28_3.9x9.9mm_P0.635mm`.

| Pin | Ad | Nereye |
|---|---|---|
| 1 | VSS | GND |
| 2 | XOUT | Y1 |
| 3 | XIN | Y1 |
| 4, 5, 6, 7 | DM4, DP4, DM3, DP3 | Boş |
| 8 | DM2 | A1 3 (D−) |
| 9 | DP2 | A1 2 (D+) |
| 10 | DM1 | 0 Ω ile CH340G 6 (UD−) |
| 11 | DP1 | 0 Ω ile CH340G 5 (UD+) |
| 12 | VD18_O | 28. pin, 10 µF + 100 nF |
| 13 | VD33 | 21. pin, 10 µF + 100 nF |
| 14 | REXT | 2,7 kΩ %1 ile GND |
| 15 | DMU | 0 Ω ile USB-C D− (A7, B7) |
| 16 | DPU | 0 Ω ile USB-C D+ (A6, B6) |
| 17, 18, 19 | XRSTJ, VBUSM, BUSJ | Her biri ayrı 100 kΩ ile 21. pine |
| 20 | VDD5 | +5V, 10 µF + 100 nF |
| 21 | VD33_O | 13. pin. Hub'ın kendi 3,3 V'u, **kartın +3V3 hattına bağlanmaz** |
| 22, 23, 24, 25, 27 | DRV, LED1, LED2, PWRJ, TESTJ | Boş |
| 26 | OVCJ | 21. pin |
| 28 | VD18 | 12. pin |

- Y1'e yük kondansatörü gerekmez, çipin içinde var. Kristali 16-20 pF yük, en fazla ±50 ppm ve en fazla 50 Ω ESR değerleriyle seç. Aynısı CH340G'nin Y2'sine de uyar.
- Yeni sürümde (Rev. B) 12, 13 ve 28 numaralı pinler kullanılmıyor. O gelirse 12 ve 28'deki kondansatörleri takma, gerisi aynı.
- Port 1 ile port 2 yer değiştirebilir, yolu hangisi kolaysa onu seç. D+ ile D− yer değiştiremez.

### CH340G

KiCad sembolü `Interface_USB:CH340G`, footprint `SOIC-16_3.9x9.9mm_P1.27mm`.

| Pin | Ad | Nereye |
|---|---|---|
| 1 | GND | GND |
| 2 | TXD | STM32 31 (PA10) |
| 3 | RXD | STM32 30 (PA9) |
| 4 | V3 | +3V3 |
| 5 | UD+ | 0 Ω ile hub 11 (DP1) |
| 6 | UD− | 0 Ω ile hub 10 (DM1) |
| 7, 8 | XI, XO | Y2, her iki uca 22 pF |
| 9-15 | CTS#, DSR#, RI#, DCD#, DTR#, RTS#, R232 | Boş |
| 16 | VCC | +3V3, 100 nF |

### A1, ST-Link modülü

| Pin | Ad | Nereye |
|---|---|---|
| 1, 7, 12 | GND | GND |
| 2 | D+ | Hub 9 (DP2) |
| 3 | D− | Hub 8 (DM2) |
| 4 | VBUS | +5V |
| MP | | Bağlanmaz, sadece mekanik |
| 5, 6 | RST, SWIM | Boş |
| 8, 13 | 3.3V | Boş. Modülün kendi regülatör çıkışı, **kartın +3V3 hattına bağlanmaz** |
| 9, 14 | 5.0V | Boş |
| 10 | CLK | SWD header, A1 tarafı |
| 11 | DIO | SWD header, A1 tarafı |

Pin numaraları `STLINK_V2_Mini` sembolünden. USB sırası 24 Aralık 2026'da multimetreyle ölçüldü: 2 numara PA12'ye (D+), 3 numara PA11'e (D−) gidiyor. 8-13 ve 9-14 modülün içinde bağlı.

### Hub atlama

Altı tane 0 Ω yeri var. Normalde ilk dördü takılı, son ikisi boş:

- USB-C D+ ve D− ile hub 16 ve 15 arası: takılı
- Hub 11 ve 10 ile CH340G 5 ve 6 arası: takılı
- USB-C D+ ve D− ile CH340G 5 ve 6 arası: **boş**

Hub çalışmazsa takılı dördü sök, boş ikisini tak.

### Diğer uçlar

- **USB-C:** VBUS (A4, A9, B4, B9) F1 üzerinden +5V'a. GND (A1, A12, B1, B12) ve gövde GND'ye. SBU pinleri boş.
- **USBLC6-2SC6:** D− 1 ve 6 numaralı, D+ 3 ve 4 numaralı pinlerden geçer. İki kanal aynı, yol kolaylaşıyorsa yer değiştirebilirler. 2 GND, 5 VBUS.
- **LDL1117S33R:** 1 GND, 2 çıkış (+3V3), 3 giriş (+5V). Sırtındaki pad de çıkış.

## 5. PCB kontrol listesi

### Yerleşim

- [ ] SMA'ları üst kenarın iki ucuna koy, aralarında en az 70 mm olsun. Modüller hemen altlarında dursun.
- [ ] RF1'i sağa, RF2'yi sola koy. İkisinin footprint'i ilk hâlinde 1 numara sol üstte duruyor. RF1 modülünü saat yönünde 90° çevir, RF2'yi çevirme, MCU'yu 180° çevir. Böylece iki modülün anten pini SMA'ya, SPI kenarı MCU'ya bakar.
- [ ] SCK ile MOSI'nin sırası MCU'da ve modülde ters, bir yerde çaprazlanacaklar. Geçişi MCU ile modülün arasında, alt katmanda kısa tut.
- [ ] USB-C, hub, CH340G ve A1'i alt kenarda topla (PDF'in 1. sayfası).
- [ ] Hub USB-C'nin hemen arkasında, saat yönünde 90° dönük olsun. 15 ve 16 numaralı pinler USB-C'ye, 8-11 öbür tarafa bakar.
- [ ] CH340G hub'ın solunda, 180° dönük olsun. UD+ ve UD− hub'a bakar.
- [ ] A1 hub'ın sağında, USB ucu hub'a baksın. Sağ alt köşedeki M3 deliğinin vida başı CLK padine değmesin.
- [ ] A1'in penceresinden hat geçmez, yolları çevresinden dolaştır.
- [ ] Alt yüze yalnızca küçük direnç ve kondansatör koy. RF hattının, modüllerin ve kristallerin altı boş kalsın.

### Hatlar

- [ ] **RF hattı:** 1,2 mm genişlik, yanlardaki GND'ye 0,3 mm boşluk. Ön hesap hedefi 50 Ω. #19'da üretici stackup verisiyle doğrula. Düz, via'sız ve 20 mm'den kısa olsun. İki yanına 3-4 mm arayla GND via'sı diz.
- [ ] **USB-C ile hub arası:** D+ ve D− yan yana, 25 mm'den kısa. 0,4 mm hat, aralarında 0,2 mm, yanlardaki GND'ye 0,2 mm yaklaşık 90 Ω verir.
- [ ] **Hub atlama dirençleri:** Boş ikisini ana hattın dibine koy. Uzun boş hat USB sinyalini bozar.
- [ ] **GND:** Alt katman mümkün olduğunca bölünmesin. 3V3 hattı SPI hatlarının altındaki GND'yi kesmesin.
- [ ] **SPI:** 33 Ω'ları süren tarafa koy. SCK ve MOSI'de MCU'nun, MISO'da modülün dibine. Modülün altından hat geçirme.
- [ ] **Ölçüm header'ları:** Hat header'ın pad'inden geçip devam etsin, yan dal bırakma.
- [ ] **NRST kondansatörü:** 7 numaralı bacağın dibine.
- [ ] **Via'lar:** Pad'in içine koyma.
- [ ] **Kurallar:** Hat ve boşluk en az 0,2 mm, via 0,6 / 0,3 mm.

### Bitirmeden

- [ ] [#20](https://github.com/efebasol/rf/issues/20) sırasında ERC ve DRC çalıştır. Hata ve uyarıları gider. Kalan istisnaları tek tek inceleyip gerekçelerini issue’ya yaz.
- [ ] Serigrafide kart adı, revizyon, tarih, RF1/RF2, her header'ın pin adları ve "Antensiz gönderme yapma" yazısı var.
- [ ] Şemada başlık bloğu ve revizyon dolu.
- [ ] USB-C footprint'i, satın alacağın parçanın çizimiyle aynı.
- [ ] 1:1 kâğıt çıktı alınmış, parçalar ve sökülmüş ST-Link kartı üstünde denenmiş.
- [x] A1'in USB padleri multimetreyle ölçüldü (24 Aralık 2026): 1 GND, 2 D+, 3 D−, 4 VBUS. Sembol ve footprint buna göre.
- [ ] [#17](https://github.com/efebasol/rf/issues/17) sırasında §3 tablolarını `pinmap.md` dosyasına taşı, netlist ile karşılaştır ve §3’te bağlantı bırak.
- [ ] Gerber en son alınmış ve görüntüleyicide kontrol edilmiş.

## 6. Firmware

JP1 ve JP2 için 0 açık, 1 takılı anlamına gelir. Takılı jumper GPIO'yu GND'ye çeker. İlk sürüm yalnızca 00 modunu destekler.

| JP1 (PB8) | JP2 (PB9) | Mod | RF1 | RF2 | Takvim |
|---|---|---|---|---|---|
| 0 | 0 | Internal P2P Test | Gateway | Node | İlk sürüm |
| 0 | 1 | Dual Node | Node 1 | Node 2 | Ertelendi |
| 1 | 0 | Single Node | Node | Sleep | Ertelendi |
| 1 | 1 | Dual Radio Gateway | Kanal U | Kanal D | Ertelendi |

| Arayüz | Kısıt |
|---|---|
| P2P | İki rol yalnız radyo üzerinden veri paylaşır. Tek kartla menzil ve bağımsız saatler doğrulanamaz. |
| Log | USART1, 921600 baud, TX DMA. HardFault sırasında DMA kullanma. |
| SPI | USART1 TX ve SPI2 RX aynı DMA1 kanalını (4) kullanır. İki SPI da DMA’sız. 72 MHz sistemde PCLK2 = 72 ve PCLK1 = 36 MHz ise SPI1 /8, SPI2 /4 ile 9 MHz. Modül sınırı 10 MHz. |
| SX1262 | Komuttan önce BUSY = 0 bekle. DIO1 IRQ, `SetDIO2AsRfSwitchCtrl(1)`. TCXO ve DIO3 ayarını modül sürümüne göre doğrula. |
| Debug | CubeMX → SYS → Serial Wire. PA15, PB3, PB4 serbest. CubeIDE → ST-LINK (OpenOCD) → Software system reset. |

## 7. Sipariş öncesi

- [ ] FR-4, 1,6 mm, 1 oz ve 2 katman. Üreticinin stackup bilgisi RF ve USB hesabıyla uyumlu.
- [ ] Engineering BOM'da her satırın MPN ve kart başına adedi kontrol edildi.
- [ ] Toplam maliyet, kargo ve gümrük özel satın alma kaydında karşılaştırıldı.
- [ ] Harici dizgi varsa CPL ve fiducial hazır.

## 8. Bring-up

| Sıra | Kontrol |
|---|---|
| 1 · Boş PCB | Enerji vermeden 5V–GND ve 3V3–GND kısa devre kontrolü. |
| 2 · Besleme ve USB | USB-C, F1, LDO, hub ve CH340G. 5 V, 3V3 ve hub 3,3 V ölçümü. USB ID’leri 1A40:0101 ve 1A86:7523. |
| 3 · Log | CH340G TXD–RXD loopback. Testten sonra köprüyü sök. |
| 4 · MCU | BOOT basılıyken RESET. CH340G üzerinden LED ve log testi yükle. |
| 5 · Debug | A1’i lehimlemeden önce ayrı dene. Montaj sonrası USB 0483:3748, debug ve MCU ID 0x410 kontrolü. |
| 6 · Radyolar | RF1 ve RF2 için ayrı ayrı reset sonrası 0x0740 ve 0x0741 kontrolü. Beklenen değerler 0x14 ve 0x24. |
| 7 · P2P | Antenleri bağla, −9 dBm ile başla. Sonuçları ilgili issue’ya kaydet. |

- Anten takmadan gönderme yapma. Modülün IPEX'i SMA ile aynı hatta, oraya ikinci anten takma.
- Aynı kartta iki antenle masa testinde −9 dBm kullan. Diğer güç seviyelerini yalnızca alıcı giriş sınırı doğrulanmış bir test düzeneğinde dene. SX1262'nin girişi için önerilen üst sınır 0 dBm, mutlak sınır +10 dBm.
- 22 dBm'i yalnızca iki kart birbirinden uzaktayken kullan. Gönderen kartta RF2'nin antenini söküp yerine 50 Ω sonlandırıcı tak.
- Harici ST-Link'i jumper'lar takılıyken bağlama, iki ST-Link aynı hattı sürer. Klonlarda pin sırası değişiyor, kabloları üstündeki yazıya göre tak.

## 9. Node

Pil, MCU adayları ve saha bağlantıları [mimari çiziminin E bölümünde](../../../docs/architecture.excalidraw).

## 10. Gateway

Besleme, RS485 ve iki radyo [mimari çiziminin F bölümünde](../../../docs/architecture.excalidraw). Saha testleri ve ikinci kart M3 kapanış koşulu değildir.

## 11. Kapsam dışı

revB'de dört katman, MCU değişimi, entegre RS485, pil, şarj devresi ve harici PA yok. RS485 için hazır modül, debug için hazır A1 kullanılır.

## Kaynaklar

- [Ra-01SH veri sayfası V1.1](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf): pinler s. 11, iç şema s. 12, tasarım önerileri s. 13 ve sonrası
- [SX1261/2 veri sayfası](https://cdn.sparkfun.com/assets/6/b/5/1/4/SX1262_datasheet.pdf): RF giriş sınırları, DIO2'nin durumu
- [FE1.1s veri sayfası](https://cdn-shop.adafruit.com/product-files/2991/FE1.1s%20Data%20Sheet%20%28Rev.%201.0%29.pdf) ve [Rev. B](https://static.chipdip.ru/lib/877/DOC030877898.pdf): pinler, kristal, 12, 13 ve 28 numaralı pinlerdeki değişiklik
- [Waveshare USB HUB HAT (B) şeması](https://files.waveshare.com/upload/5/5c/USB_HUB_HAT_%28B%29_SchDoc.pdf): FE1.1S'in çevresindeki parçalar bu karttan alındı
- [CH340 veri sayfası](https://mikrocontroller.net/attachment/528524/CH340DS1.PDF): V3 ve kristal bağlantısı
- [STM32F103C8](https://www.st.com/en/product/stm32f103c8.html): Stop modu akımı

RF ve USB ön hesabı 1,51 mm FR-4, εr 4,5, 35 µm bakır ve lehim maskesi varsayar. Üretimden önce gerçek stackup ile doğrula.

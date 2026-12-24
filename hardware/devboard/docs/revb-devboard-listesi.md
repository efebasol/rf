# LoRa devboard revB

Kart: 2 × Ra-01SH, STM32F103C8T6, tek USB-C kablo, 2 katman, en fazla 100 × 100 mm  
Tarih: 24 Aralık 2026  
Durum: kararlar tamam, USB köşesi yerleştiriliyor  
Çizimler: `revb-devboard-semalar.pdf`

Bu kartın işi protokolü hızlı yazmak. Öncelik sırası: kesilmeyen log, kolay debug, radyo hatlarını ölçebilmek, düşük fiyat. Pil, kutu ve saha koşulları node ile gateway kartlarının işi (9. ve 10. bölüm).

## 1. Kararlar

1. revA iptal, revB sıfırdan çiziliyor. En fazla 100 × 100 mm, 2 katman, JLCPCB standartları.
2. Kartta tek STM32F103C8T6 ve iki Ra-01SH var. Node ve gateway rolleri aynı programda çalışır. Menzil testi için aynı karttan bir tane daha dizilir.
3. Alt yüze parça konabilir. Modüller, MCU ve konnektörler üstte kalır.
4. Klon [ST-Link V2](https://www.motorobit.com/st-link-v2-mini-programmer-metal-case) kasasından ve USB fişinden sökülür, kartı A1 modülü olarak devboard'a lehimlenir. SWDIO ve SWCLK iki jumper üzerinden MCU'ya gider.
5. Bilgisayara yalnızca USB-C gider. Güç, kod, debug ve log bu kablodan geçer.
6. USB-C karttaki hub'a (FE1.1S) girer. Hub'ın bir çıkışı CH340G'ye, bir çıkışı A1'e gider.
7. Log USART1'den CH340G'ye gider, CubeIDE'nin konsolunda görünür. RTT ve F103'ün kendi USB'si kullanılmaz.
8. Eski listede node ve gateway'e bırakılan maddelerden devboard'da yapılabilenler bu karta alındı.

### Riskler ve B planı

| Risk | Önlem |
|---|---|
| Hub çalışmaz | 0 Ω köprülerle atlanır, log ve kod yükleme CH340G'den devam eder. A1'in USB fişi söküldüğü için bilgisayara takılamaz, debug için SWD header'ına harici ST-Link bağlarsın. |
| A1'in USB pad sırası footprint'ten farklı çıkar | 24 Aralık'ta ölçüldü, footprint aynı. Başka bir klon kullanılırsa yeniden ölçülür, ters VBUS modülü yakar. |
| CubeIDE klon ST-Link'i kabul etmez | Debug ayarında "ST-LINK (OpenOCD)" seçilir. Klonun firmware'i hiç güncellenmez. |
| A1 bozulur ya da CLK teli kopar | Jumper'ları çıkar, MCU tarafına harici ST-Link tak. Kod CH340G üzerinden de yüklenir: BOOT basılıyken RESET'e bas, STM32CubeProgrammer'da UART'ı seç. |
| STM32F103 sahte çıkar | Almadan önce satıcıya orijinal mi diye sorulur. CubeIDE sahte çipte "Could not verify ST device" hatası verir. |
| İki anten birbirini bastırır | SMA'lar kartın iki ucunda durur, masada güç -9 dBm'de kalır. |
| Gümrük masrafı beklenenden yüksek çıkar | Sipariş vermeden önce sorulur (7. bölüm). |

## 2. Kartta olacaklar

| Blok | Parça | Nasıl olacak |
|---|---|---|
| USB girişi | USB-C 16 pin, [USBLC6-2SC6](https://www.lcsc.com/product-detail/C7519.html), F1 | CC1 ve CC2'ye ayrı ayrı 5,1 kΩ. ESD konnektörün dibinde. F1, 0,75 A tutma akımlı resetlenebilir sigorta. |
| Hub | [FE1.1S](https://www.komponentci.net/fe11s-usb-20-yuksek-hizli-4-portlu-hub-denetleyici-ic-pmu7092), Y1 12 MHz | Bütün pinleri 4. bölümde. |
| Log | [CH340G](https://www.motorobit.com/ch340g-sop-16-usb-to-serial-converter-ic), Y2 12 MHz, 2 × 22 pF | +3V3'ten beslenir. |
| ST-Link | A1, `rf_footprints:STLINK_V2_Mini` | Sökülmüş klon kartı. Kristalli yüz alta gelir, altında pencere var. Pinleri 4. bölümde. |
| SWD | 2×3 header, 2 jumper | Satırlar CLK, DIO, GND. Bir sütun A1, öbür sütun MCU. Jumper'lar takılıyken A1 bu kartı programlar. Çıkarınca A1 ile ikinci kartı programlarsın ya da MCU'ya harici ST-Link bağlarsın. |
| MCU | [STM32F103C8T6](https://www.entegredunyasi.com.tr/urun/stm32f103c8t6), 8 MHz ve 32,768 kHz kristal | Her VDD'ye 100 nF, toplamda bir 10 µF. VDDA'ya ferrit, 100 nF ve 1 µF. |
| Besleme | [LDL1117S33R](https://www.st.com/en/power-management/ldl1117.html) | Girişe ve çıkışa 10 µF. |
| Radyolar | 2 × [Ra-01SH](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf) | Her birine 10 µF ve 100 nF, yanına 47 µF için boş yer. Besleme hattına akım ölçmek için jumper. NSS'e 10 kΩ pull-up. SCK, MOSI ve MISO'ya 33 Ω seri direnç. |
| RF çıkışı | 2 × SMA | Pi ağı yeri revA'daki gibi: seri 0 Ω takılı, paraleller boş. Antene 0,5 pF altı ESD diyodu için boş yer. |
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
| 8 MHz kristal | PD0, PD1 | 5, 6 | revA'daki X1 ve 2 × 30 pF |
| 32,768 kHz kristal | PC14, PC15 | 3, 4 | revA'daki X2 ve 2 × 4,7 pF |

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

## 5. Çizerken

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

- [ ] **RF hattı:** 1,2 mm genişlik, yanlardaki GND'ye 0,3 mm boşluk. 1,6 mm kalınlıkta 2 katmanda yaklaşık 50 Ω verir. revA'daki 0,2 mm boşluk 45 Ω'a düşüyordu. Düz, via'sız ve 20 mm'den kısa olsun. İki yanına 3-4 mm arayla GND via'sı diz.
- [ ] **USB-C ile hub arası:** D+ ve D− yan yana, 25 mm'den kısa. 0,4 mm hat, aralarında 0,2 mm, yanlardaki GND'ye 0,2 mm yaklaşık 90 Ω verir.
- [ ] **Hub atlama dirençleri:** Boş ikisini ana hattın dibine koy. Uzun boş hat USB sinyalini bozar.
- [ ] **GND:** Alt katman mümkün olduğunca bölünmesin. 3V3 hattı SPI hatlarının altındaki GND'yi kesmesin, revA'da kesiyordu.
- [ ] **SPI:** 33 Ω'ları süren tarafa koy. SCK ve MOSI'de MCU'nun, MISO'da modülün dibine. Modülün altından hat geçirme.
- [ ] **Ölçüm header'ları:** Hat header'ın pad'inden geçip devam etsin, yan dal bırakma.
- [ ] **NRST kondansatörü:** 7 numaralı bacağın dibine. revA'da 25 mm uzaktaydı.
- [ ] **Via'lar:** Pad'in içine koyma. revA'da beş pad'de vardı.
- [ ] **Kurallar:** Hat ve boşluk en az 0,2 mm, via 0,6 / 0,3 mm.

### Bitirmeden

- [ ] ERC ve DRC istisnasız temiz.
- [ ] Serigrafide kart adı, revizyon, tarih, RF1/RF2, her header'ın pin adları ve "Antensiz gönderme yapma" yazısı var.
- [ ] Şemada başlık bloğu ve revizyon dolu.
- [ ] USB-C footprint'i, satın alacağın parçanın çizimiyle aynı.
- [ ] 1:1 kâğıt çıktı alınmış, parçalar ve sökülmüş ST-Link kartı üstünde denenmiş.
- [x] A1'in USB padleri multimetreyle ölçüldü (24 Aralık 2026): 1 GND, 2 D+, 3 D−, 4 VBUS. Sembol ve footprint buna göre.
- [ ] Yeni `pinmap.md` 3. bölümle aynı.
- [ ] Gerber en son alınmış ve görüntüleyicide kontrol edilmiş.

## 6. Yazılım

- **Üç düzen, tek program.** Kod değişmez, jumper değişir:

| JP1 (PB8) | JP2 (PB9) | Kart ne yapar |
|---|---|---|
| Boş | Fark etmez | İki rol birden çalışır, masa testi |
| Takılı | Boş | Yalnızca node |
| Takılı | Takılı | Yalnızca gateway |

```c
if (!jumper(JP1)) {
    link_init(&a, &radio1, ROLE_GATEWAY);
    link_init(&b, &radio2, ROLE_NODE);
} else {
    link_init(&a, &radio1, jumper(JP2) ? ROLE_GATEWAY : ROLE_NODE);
    radio_sleep(&radio2);
}
```

- **İki rol birbirinin değişkenine bakmaz.** Yalnızca radyodan konuşur. Bu kurala uyarsan iki karta geçince kod aynen çalışır.
- **Log:** USART1, 921600 baud (CubeIDE konsolunun listesinde var), gönderim DMA ile. HardFault'ta DMA'sız yaz ki son satır kaybolmasın.
- **DMA çakışması:** USART1 gönderimi ile SPI2 alımı aynı kanalda (DMA1 kanal 4). Radyoların SPI'ını DMA'sız sür. 255 bayt 9 MHz'te 1 ms'den kısa sürer, DMA'ya gerek yok.
- **SPI saati 9 MHz:** 72 MHz sistem saatinde SPI1'i 8'e, SPI2'yi 4'e böl. Modülün sınırı 10 MHz.
- **SX1262:** `SetDIO2AsRfSwitchCtrl` komutunu 1 ile gönder. Modülde TCXO yok, DIO3 ayarı yapma. Kesme için DIO1 yeter. Her komuttan önce BUSY'nin 0 olmasını bekle.
- **SWD ayarı:** CubeMX'te SYS > Debug > Serial Wire seç. JTAG kapanır, PA15, PB3 ve PB4 boşa çıkar, SWD açık kalır. Seçmezsen ilk yüklemeden sonra ST-Link karta bağlanamaz. Öyle kalırsan BOOT basılıyken RESET'e bas ve yeniden yükle.
- **CubeIDE:** Debug aracı "ST-LINK (OpenOCD)", reset modu "Software system reset".

## 7. Sipariş vermeden önce

- [ ] **Gümrük masrafını sor.** Şubat 2026'dan beri yurt dışı sitelerden verilen siparişler, tutarı ne olursa olsun normal ithalat işlemine giriyor. JLCPCB'ye ve kargo firmasına toplam masrafı sor, Türkiye'deki bir PCB üreticisinden de fiyat al.
- [ ] **Kart:** 2 katman, FR-4, 1,6 mm, 1 oz bakır. RF hattı bu kalınlığa göre hesaplı.
- [ ] **Parçaları iki kart için al:** 4 modül, 4 SMA, 4 tane 868 MHz anten. İkinci kartta A1 boş kalabilir, onu ilk kartın ST-Link'i programlar.
- [ ] **BOM'u tamamla.** Her satırda parça numarası ve satıcı olsun. revA'da olan direnç ve kondansatörlerin LCSC kodları geçerli. 33 Ω, 2,7 kΩ %1, 4,7 kΩ, 100 kΩ ve 22 pF yeni.
- [ ] **Dizdireceksen** konum dosyası (CPL) ve fiducial ekle.

23 Aralık 2026'da Türkiye'de stokta gördüklerim, fiyatlara KDV dâhil:

| Parça | Fiyat | Satıcı |
|---|---|---|
| FE1.1S | 43,81 TL | [komponentci.net](https://www.komponentci.net/fe11s-usb-20-yuksek-hizli-4-portlu-hub-denetleyici-ic-pmu7092) |
| CH340G | 40,95 TL | [motorobit.com](https://www.motorobit.com/ch340g-sop-16-usb-to-serial-converter-ic) |
| STM32F103C8T6 | 136,08 TL | [entegredunyasi.com.tr](https://www.entegredunyasi.com.tr/urun/stm32f103c8t6), en az 500 TL sipariş |
| USB-C 16 pin (IC-266B-4) | 13,38 TL | [komponentci.net](https://www.komponentci.net/ic-266b-4-disi-type-c-soket-usb-c-konnektor-sase-16-pin-pmu7205) |
| Klon ST-Link V2, yedek istersen | 233,10 TL | [motorobit.com](https://www.motorobit.com/st-link-v2-mini-programmer-metal-case) |

## 8. Kart gelince

Hepsini birden dizme. Sırayla git, her adımı görmeden sonrakine geçme.

1. Boş kartta 5V-GND ve 3V3-GND arasında kısa devre olmadığını ölç.
2. USB-C, F1, LDO, hub ve CH340G kısmını diz. Kabloyu tak, 5V'u, 3V3'ü ve hub'ın 3,3 V'unu ölç. Bilgisayarda hub (1A40:0101) ve CH340 (1A86:7523) görünmeli. Windows'ta Aygıt Yöneticisi'nde cihazın Donanım Kimlikleri'ne bak.
3. CH340G'nin TXD ve RXD pinlerini birbirine köprüle. Terminalde yazdığın geri gelmeli. Sonra köprüyü sök.
4. MCU'yu diz. BOOT basılıyken RESET'e bas, LED yakıp log yazan ilk programı CH340G üzerinden yükle.
5. A1'i başka bir ST-Link ile dene, çalışıyorsa lehimle ve jumper'ları tak. Üçüncü cihaz (0483:3748) görünmeli, CubeIDE'den debug açılmalı, çip kimliği 0x410 okunmalı.
6. RF1 modülünü diz. SX1262'nin 0x0740 ve 0x0741 register'larını oku, resetten sonra 0x14 ve 0x24 gelmeli. Aynısını RF2'de yap.
7. Antenleri tak. -9 dBm'de iki radyo arasında paket gönder.
8. İkinci kartı diz, menzil testine geç.

Kurallar:

- Anten takmadan gönderme yapma. Modülün IPEX'i SMA ile aynı hatta, oraya ikinci anten takma.
- İki anten aynı karttayken gücü -9 dBm'de tut. SX1262'nin girişi için önerilen üst sınır 0 dBm, mutlak sınır +10 dBm.
- 22 dBm'i yalnızca iki kart birbirinden uzaktayken kullan. Gönderen kartta RF2'nin antenini söküp yerine 50 Ω sonlandırıcı tak.
- Harici ST-Link'i jumper'lar takılıyken bağlama, iki ST-Link aynı hattı sürer. Klonlarda pin sırası değişiyor, kabloları üstündeki yazıya göre tak.

### Node ve gateway'e geçmeden önce

- [ ] Paket yapısı, ACK ve tekrar gönderme iki ayrı kart arasında çalışıyor.
- [ ] Kart resetlenince ya da paket kaybolunca sistem kendi toparlanıyor.
- [ ] Farklı mesafeler için paket kaybı, RSSI ve SNR kaydı var.
- [ ] Flash, RAM, pin ihtiyacı ve uyku süresi ölçülmüş.

## 9. Node'a özel

Pille çalışan, sahada duran kart. Bunların hiçbirini devboard'a koyma.

1. **Tek radyo.** Bir node hem gönderip hem kendini dinlemez.
2. **MCU'yu protokol bitince seç.** İlk aday STM32WL ailesi, örneğin [STM32WLE5CCU6](https://www.lcsc.com/product-detail/C2888218.html). Radyosu SX126x komutlarıyla çalışıyor, devboard'daki sürücünün büyük kısmı taşınır. F103 node'a uygun değil, Stop modunda yaklaşık 14 µA çekiyor. [STM32L431CBT6](https://www.st.com/en/microcontrollers-microprocessors/stm32l431cb.html)'yı pahalı olduğu için eledim.
3. **LDO'yu değiştir.** LDL1117 boşta 250 µA çekiyor, 2.400 mAh pili tek başına yaklaşık 13 ayda bitirir. Boşta 5 µA'dan az çeken, en az 300 mA verebilen bir LDO seç.
4. **USB, hub ve CH340G koyma.** Log için 3 pinli UART header yeter.
5. **Güç LED'i koyma** ya da lehim köprüsüyle ayır.
6. **Pil girişi:** ters bağlantı koruması ve gerilim ölçümü. Ölçüm bölücüsü kapatılabilsin, yoksa sürekli akım çeker.
7. **Önce kutuyu seç,** kartı ona göre çiz. Dört M3 delik, konnektörler kenarda.
8. **SWD için küçük konnektör,** 1,27 mm 10 pin.
9. **Antene ESD diyodu,** 0,5 pF altı. Devboard'da boş bıraktığın yer burada dolar.
10. **SMD'ler tek yüzde,** fiducial ve konum dosyası hazır. Dizgi ucuzlar.
11. **4 katmana geçersen RF hattını yeniden hesapla.** Üst katmanla GND arası yaklaşık 0,21 mm'ye iner, 50 Ω için hat yaklaşık 0,35 mm olur. Devboard'daki 1,2 mm orada 23 Ω verir.

## 10. Gateway'e özel

Panoda duran, sürekli beslenen kart.

1. **9-36 V giriş.** Sıra: sigorta, ters bağlantı koruması, TVS, DC-DC, radyo için ayrı LDO. Radyonun beslemesinde dalgalanma 30 mV'u geçmesin.
2. **İzole RS485.** Pinler devboard'daki Modbus header'ı ile aynı: PA2, PA3 ve DE için PA1. 120 Ω sonlandırma jumper ile seçilsin, çıkış vidalı klemens olsun.
3. **İki radyo.** Radyo-U Kanal U'yu dinler, Radyo-D Kanal D'den gönderir ([karar 0004](../../../docs/decisions/0004-gateway-iki-radyo-iki-kanal.md)). Antenlerin ne kadar uzakta duracağı devboard'daki ölçümden sonra belli olur.
4. **Servis portu:** USB-C ve CH340G yeter, hub gerekmez.
5. **Kutu, M3 delikler, anten ESD'si, tek yüzde SMD ve 4 katman notu** node ile aynı.

## 11. Bu kartta yapma

- 4 katmana geçme. Fiyatı artırır, bu kartın işi için gerekmez.
- STM32WL ya da L4'e geçme. MCU'yu, radyoyu ve protokolü aynı anda değiştirirsen hatanın nereden geldiğini bulamazsın.
- RS485, pil ve şarj devresi koyma. RS485'i hazır modülle dene.
- Harici PA ekleme. Önce 22 dBm ile gerçek menzili ölç.
- Klon ST-Link'in devresini sıfırdan çizme. Onu ST-Link yapan şey içindeki yazılım, boş bir STM32F103 dizersen ST-Link olmaz. Hazır kartı A1 olarak lehimliyoruz, yazılımı içinde geliyor.

## 12. Eski listeden ne nereye gitti

Numaralar revA'dan kalan eski kontrol listesinin 2. bölümünden (repoda yok).

- **Devboard'a taşınanlar:** 5 (TXEN, RXEN, DIO2, DIO3 bağlanmaz), 6 (SPI dirençleri), 7 (NRST kondansatörü, via'lar), 8'in USB kısmı, 9 (radyo kondansatörleri, akım ölçümü), 10'un M3 delikleri, 11'in test noktaları, 12'nin başlık bloğu ve BOM kısmı.
- **Değişenler:** 1 (devboard'da iki radyo var), 2 ve 3 (2 katman, RF hattı 1,2 mm genişlik ve 0,3 mm boşlukla), 4 (alt yüz serbest), 13 (L431 yerine STM32WL adayı).
- **Node'da kalanlar:** 14, 15, 16.
- **Gateway'de kalanlar:** 17, 18.

## Kaynaklar

- [Ra-01SH veri sayfası V1.1](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf): pinler s. 11, iç şema s. 12, tasarım önerileri s. 13 ve sonrası
- [SX1261/2 veri sayfası](https://cdn.sparkfun.com/assets/6/b/5/1/4/SX1262_datasheet.pdf): RF giriş sınırları, DIO2'nin durumu
- [FE1.1s veri sayfası](https://cdn-shop.adafruit.com/product-files/2991/FE1.1s%20Data%20Sheet%20%28Rev.%201.0%29.pdf) ve [Rev. B](https://static.chipdip.ru/lib/877/DOC030877898.pdf): pinler, kristal, 12, 13 ve 28 numaralı pinlerdeki değişiklik
- [Waveshare USB HUB HAT (B) şeması](https://files.waveshare.com/upload/5/5c/USB_HUB_HAT_%28B%29_SchDoc.pdf): FE1.1S'in çevresindeki parçalar bu karttan alındı
- [CH340 veri sayfası](https://mikrocontroller.net/attachment/528524/CH340DS1.PDF): V3 ve kristal bağlantısı
- [STM32F103C8](https://www.st.com/en/product/stm32f103c8.html): Stop modu akımı
- [ST'nin ST-Link yazılımı hakkındaki cevabı](https://community.st.com/stm32-mcus-boards-and-hardware-tools-26/how-to-get-the-official-firmware-of-the-debugger-stlink-v2-1-21045): kendi kartında kullanmak için verilmiyor
- [Gümrük düzenlemesi haberi, TRT Avaz](https://www.trtavaz.com.tr/haber/tur/turkistandan/turkiye-yurt-disi-alisverisinde-yeni-donem-basladi/695e574fc348a493cd91ceb9)

RF ve USB hat genişlikleri kendi hesabım (1,51 mm FR-4, εr 4,5, 35 µm bakır, lak dâhil). FE1.1S ve CH340G pinlerini veri sayfaları ve KiCad sembolleriyle, STM32 bacak numaralarını revA'nın KiCad dosyasıyla karşılaştırdım. A1'in pinleri `STLINK_V2_Mini` sembolünden geldi. Kart henüz üretilmedi ve denenmedi.

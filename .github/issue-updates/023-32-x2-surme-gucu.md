---
issue: 23
replace_body: true
---
### Alan

Firmware

### Kart

devboard

### Amaç

Radyo sürücüsüne ve protokole geçmeden önce temel yapıyı kurmak: saat, GPIO, UART log, SPI, interrupt, debug ve jumper'dan mod okuma.

| JP1 | JP2 | Mod | RF1 | RF2 | Takvim |
|---|---|---|---|---|---|
| 0 | 0 | Internal P2P Test | Gateway | Node | İlk sürüm |
| 0 | 1 | Dual Node | Node 1 | Node 2 | Ertelendi |
| 1 | 0 | Single Node | Node | Sleep | Ertelendi |
| 1 | 1 | Dual Radio Gateway | Kanal U | Kanal D | Ertelendi |

0 jumper yok, 1 jumper takılı demektir.

### Yapılacaklar

- [ ] LED yakıp log yazan ilk program CH340N üzerinden yüklendi
- [ ] X2 (8 MHz) çalışırken OSC_IN'deki salınım ölçüldü, sürme gücü 100 µW'ı geçmiyor. Sınır yaklaşık 1,9 V tepeden tepeye. Probun kapasitesi bu sınırı düşürür, hesaba katılır (#14).
- [ ] Log: USART1, 921600 baud, gönderim DMA ile. HardFault'ta DMA'sız yazılır.
- [ ] Açılışta kart, revizyon ve firmware sürümü loga yazılıyor
- [ ] GPIO, buton ve LED'ler çalışıyor, interrupt ile buton okunuyor
- [ ] SPI1 ve SPI2 9 MHz'te (SPI1 /8, SPI2 /4) ve DMA'sız. USART1 TX ile SPI2 RX aynı DMA kanalında.
- [ ] JP1 ve JP2 okunuyor, 00 modu seçiliyor. Diğer modlar loga "desteklenmiyor" yazar.
- [ ] CubeMX: SYS > Debug > Serial Wire. CubeIDE: "ST-LINK (OpenOCD)", "Software system reset".

### Kritik noktalar

- Şimdilik yalnız 00 modu çalışır. JP tablosu mantıksaldır, jumper takılıyken GPIO düşük okunur.
- İki rol aynı MCU'da protokol verisini ortak değişkenle paylaşmaz, yalnız radyodan konuşur.
- Serial Wire seçilmezse ilk yüklemeden sonra ST-Link karta bağlanamaz.

### Referanslar

- [Pin tablosu](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) · [Devboard · B4 ve B7](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- `pinmap.md` (#17)

### Kabul kriterleri

- Kart açılınca sürümünü ve modunu loga yazıyor, log kesilmiyor.
- İki SPI hattı ve buton interrupt'ı çalışıyor.

### Sonuçlar

Açılış logu ve SPI'ın mantık analizörü ya da loopback çıktısı.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17, #22, #26

### Öncelik

Yüksek

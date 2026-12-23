---
issue: 23
replace_body: true
---
### Alan

Firmware

### Kart

devboard

### Ne yapılacak

Protokol koduna geçmeden önce temel yapı kurulur: jumper'a göre rol seçimi, kesilmeyen log, iki radyonun SPI sürücüsü ve SX1262'nin ilk ayarları. İki rolün sadece radyo üzerinden konuşması kuralı, kodun ileride node ve gateway kartlarına değişmeden taşınabilmesi için.

### Yapılacaklar

- [ ] Jumper ile rol seçimi (JP1/JP2 tablosu, [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 6. bölüm)
- [ ] İki rol birbirinin değişkenine bakmaz, sadece radyodan konuşur
- [ ] Log: USART1, 921600 baud, gönderim DMA ile. HardFault'ta DMA'sız yazılır.
- [ ] SPI 9 MHz (SPI1 /8, SPI2 /4) ve DMA'sız. USART1 TX ile SPI2 RX aynı DMA kanalında.
- [ ] SX1262: `SetDIO2AsRfSwitchCtrl(1)`, DIO3 ayarı yok, kesme DIO1, her komuttan önce BUSY = 0
- [ ] CubeMX: SYS > Debug > Serial Wire. CubeIDE: "ST-LINK (OpenOCD)", "Software system reset".

### Ne zaman bitmiş sayılır

Tek program jumper'a göre rol seçiyor, USART1'den log yazıyor ve iki radyoyla 9 MHz SPI üzerinden konuşuyor.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #24

### Öncelik

Orta

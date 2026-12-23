---
title: "revB firmware: temel altyapı"
labels: tür: görev, alan: firmware, kart: devboard, rev: B
---
- [ ] Jumper ile rol seçimi (JP1/JP2 tablosu, [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 6. bölüm)
- [ ] İki rol birbirinin değişkenine bakmaz, sadece radyodan konuşur
- [ ] Log: USART1, 921600 baud, gönderim DMA ile. HardFault'ta DMA'sız yazılır.
- [ ] SPI 9 MHz (SPI1 /8, SPI2 /4) ve DMA'sız. USART1 TX ile SPI2 RX aynı DMA kanalında.
- [ ] SX1262: `SetDIO2AsRfSwitchCtrl(1)`, DIO3 ayarı yok, kesme DIO1, her komuttan önce BUSY = 0
- [ ] CubeMX: SYS > Debug > Serial Wire. CubeIDE: "ST-LINK (OpenOCD)", "Software system reset".

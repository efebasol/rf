---
issue: 16
check: all
close: completed
---

Kabul kriterleri sağlandı. İki header'ın sırası yukarıdaki listeden farklı çizildi, geçerli olan şema ve [B6](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw):

| Header | Pin sırası |
|---|---|
| Modbus (J9) | 3V3, DE, TX, RX, GND |
| I2C (J10) | 3V3, SCL, SDA, GND |
| Radyo ölçümü (J4, J6) | BUSY, DIO1, MISO, MOSI, NSS, RST, SCK, GND |

Kullanıcı butonu (SW3) 10 kΩ ile GND'ye, basılınca 3V3'e bağlanır: basılı 1, yükselen kenar. MPN ve footprint'lerin gerçek parçayla karşılaştırılması #33'te yapılacak. Modbus header'ının "yalnızca 3,3 V modül" yazısı PCB çiziminde serigrafiye eklenecek.

### Sonuçlar

ERC: 0 hata (KiCad 10, PR #54). Netlist'teki 48 MCU pini [pin tablosuyla](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) aynı.

| Blok | Şemada |
|---|---|
| Header'lar | J4, J6 radyo ölçümü · J7 debug · J9 Modbus · J10 I2C |
| Rol jumper'ları | J8, 2×2: JP1 (PB8) ve JP2 (PB9), karşı pinler GND |
| LED'ler | D4 güç · D1 durum · D5 RF1 · D6 RF2, 1 kΩ |
| Kullanıcı butonu | SW3 (PB5) |
| GND test noktası | 6 |
| M3 delik | H1–H4, GND'ye bağlı |

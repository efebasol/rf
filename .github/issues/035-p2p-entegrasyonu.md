---
title: "[M3-04] RF1–RF2 P2P entegrasyonu"
milestone: M3 — P2P Communication
labels: tür: görev, alan: firmware, alan: protokol, kart: devboard, rev: B, öncelik: yüksek
---
### Alan

Firmware

### Kart

devboard

### Amaç

Paket kodunu, ACK katmanını ve SX1262 sürücüsünü tek kartta birleştirmek. Internal P2P Test modunda RF1 gateway, RF2 node rolündedir ve ikisi yalnız radyo üzerinden konuşur.

### Yapılacaklar

- [ ] JP1 = 0, JP2 = 0 ile Internal P2P Test modu başlıyor
- [ ] RF1 → RF2 data, RF2 → RF1 ACK
- [ ] RF2 → RF1 data, RF1 → RF2 ACK
- [ ] Timeout ve retry gerçek radyoda çalışıyor
- [ ] ACK bilerek düşürülünce paket ikinci kez işlenmiyor
- [ ] Her paket loga yazılıyor: yön, sequence number, deneme, sonuç, RSSI, SNR

### Kritik noktalar

- İki rol protokol verisini ortak değişkenle paylaşmaz.
- Rol tablosu #23'te. Diğer modlar ertelendi.
- Bağımsız saat, menzil ve iki gateway radyosunun eşzamanlı çalışması bu testle doğrulanmış sayılmaz.
- Antensiz gönderme yok, güç −9 dBm'den başlar.

### Referanslar

- #23, #27, #29, #30
- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), C ve D frame'leri

### Kabul kriterleri

- İki yönde de data ve ACK akışı çalışıyor.
- Düşürülen ACK sonrası retry başarılı ve tekrar işlenen paket yok.

### Sonuçlar

İki yönün paket logu ve düşürülen ACK senaryosunun logu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#23, #30

### Öncelik

Yüksek

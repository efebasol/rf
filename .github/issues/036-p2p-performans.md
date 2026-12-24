---
title: "[M3-05] P2P performans doğrulaması"
milestone: M3 — P2P Communication
labels: tür: görev, alan: protokol, kart: devboard, rev: B, öncelik: yüksek
---
### Alan

Protokol

### Kart

devboard

### Amaç

Tek kartta RF1 ile RF2 arasındaki haberleşmenin ne kadar güvenilir ve hızlı olduğunu ölçmek. Bu ölçüm M3'ün kapanış kanıtıdır.

### Yapılacaklar

- [ ] RF1 TX → RF2 RX ve ters yön
- [ ] Farklı TX power seviyeleri
- [ ] Her koşulda en az 1000 paket
- [ ] Rapor: PDR, First Attempt Success Rate, PER, Average Latency, Maximum Latency, Retry Count, Duplicate Count, RSSI/SNR, Throughput
- [ ] Test kaydı: kart ve firmware sürümü, yön, radyo ayarları, paket boyu, TX power, ortam, deneme sayıları

### Kritik noktalar

- Aynı pakete ait retry yeni teslimat sayılmaz.
- Tekrar alınan paket ile ikinci kez işlenen paket ayrı sayılır.
- Aynı kartta güç artırılmadan önce alıcı girişinin sınırı hesaplanır (listenin 8. bölümü).
- Receiver desensitization, eşzamanlı gateway TX/RX ve menzil testi ertelendi.
- Diğer eşikler ilk ölçümden sonra değerlendirilir.

### Referanslar

- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), H frame'i
- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 8. bölüm

### Kabul kriterleri

- En az 1000 pakette en az %99 ACK ile doğrulanmış teslimat.
- Tekrar işlenen paket sayısı sıfır.
- Test koşulları kayıtlı.

### Sonuçlar

Ölçüm tablosu, ham log ve test koşulları.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #30

### Öncelik

Yüksek

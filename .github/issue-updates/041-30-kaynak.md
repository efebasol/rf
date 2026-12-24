---
issue: 41
replace_body: true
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
- [ ] İki yön ve tüm test koşulları toplamında en az 1.000 benzersiz DATA paketi. Her yön ve TX power için örnek sayısını ayrı kaydet.
- [ ] Rapor: PDR, First Attempt Success Rate, PER, Average Latency, Maximum Latency, Retry Count, Duplicate Count, RSSI/SNR, Throughput
- [ ] Test kaydı: kart ve firmware sürümü, yön, radyo ayarları, paket boyu, TX power, ortam, deneme sayıları

### Kritik noktalar

- Aynı pakete ait retry yeni teslimat sayılmaz.
- Tekrar alınan paket ile ikinci kez işlenen paket ayrı sayılır.
- Aynı kartta iki antenle masa testi −9 dBm’de yapılır. Farklı güç seviyeleri için önce test düzeneğinde alıcı giriş sınırını doğrula (teknik değerler tablosu).
- Receiver desensitization, eşzamanlı gateway TX/RX ve menzil testi ertelendi.
- Diğer eşikler ilk ölçümden sonra değerlendirilir.

### Referanslar

- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), H frame'i
- [Mimari · H1–H3](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw) · [Teknik değerler](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md)

### Kabul kriterleri

- Toplam en az 1.000 benzersiz DATA paketinin en az %99’u için eşleşen ACK alındı. Her paket bir kez sayılır. Yön ve güç bazında sonuçları ayrıca göster.
- Tekrar işlenen paket sayısı sıfır.
- Test koşulları kayıtlı.

### Sonuçlar

Ölçüm tablosu, ham log ve test koşulları.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #30, #40

### Öncelik

Yüksek

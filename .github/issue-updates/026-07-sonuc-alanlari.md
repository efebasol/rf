---
issue: 26
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

#25'te test edilip pinleri ölçülen ST-Link modülü (A1) karta lehimlenir ve SWD jumper'ları takılır. Kart geldikten sonra #22'nin 5. adımında yapılır: MCU, CH340G üzerinden programlanıp çalıştığı görüldükten sonra. Böylece bir sorun çıkarsa A1'den mi karttan mı geldiği ayrılabilir.

### Yapılacaklar

- [ ] Kart kristalli yüzü alta gelecek şekilde düz oturuyor
- [ ] MP yarıkları üstten lehimlendi
- [ ] 1-9 numaralı pad'ler ana kartın arkasından, deliklerden lehimlendi
- [ ] 10 (CLK) ve 11 (DIO) telle bağlandı
- [ ] SWD jumper'ları takıldı

- [ ] Bağlantılar ve komşu pad'ler arası kısa devre kontrol edildi
- [ ] Bilgisayar ST-Link'i görüyor
- [ ] Bir STM32'ye bağlanıp program yüklenebiliyor

### Ne zaman bitmiş sayılır

Kart ana karta takılı hâldeyken bir STM32'yi sorunsuz programlıyor.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #25

### Öncelik

Yüksek

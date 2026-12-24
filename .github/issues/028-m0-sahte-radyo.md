---
title: radio.h arayüzü ve sahte radyo
labels: tür: görev, alan: firmware, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Firmware

### Kart

kart bağımsız

### Ne yapılacak

Protokol kodunun radyoya açılan tek kapısı `radio.h` olur: gönder, dinle, kanal boş mu bak (CAD), uyu. Altına şimdi bilgisayarda çalışan sahte bir radyo takılır, kart gelince gerçek SX1262 sürücüsü. Protokol kodu ikisi arasındaki farkı bilmez.

Sahte radyo gerçeğinden iyi davranırsa testler yalan söyler. Üç kurala dikkat et: aynı anda gönderen iki cihazın paketi bozulur, gönderen cihaz o sırada duymaz, paket havada kaldığı süre kadar sonra ulaşır. Saat de sahte olmalı, yoksa bir saatlik test gerçekten bir saat sürer.

### Yapılacaklar

- [ ] `firmware/protocol/radio.h`: gönder, dinle, CAD, uyku ve olayların nasıl bildirildiği
- [ ] `firmware/sim/`: ortak bir "hava", kayıp oranı, gecikme ve çakışma ayarlanabiliyor
- [ ] Havada kalma süresi hesabı: 13 bayt SF7'de 46 ms, 22 bayt 57 ms çıkmalı
- [ ] Sahte saat ve tohumlu rastgelelik: aynı tohum aynı sonucu verir
- [ ] CMake ile Mac'te ve Windows'ta derleniyor, GitHub Actions'ta çalışıyor
- [ ] İki cihazlık örnek: biri yolluyor, öbürü cevap veriyor

### Ne zaman bitmiş sayılır

İki sahte cihaz arasında 1000 paket gönderiliyor. Kayıp %0 iken 1000'i, %20 iken yaklaşık 800'ü ulaşıyor. Aynı tohumla sonuç birebir aynı.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#27, #30, #31

### Öncelik

Yüksek

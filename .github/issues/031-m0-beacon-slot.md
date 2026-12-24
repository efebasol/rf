---
title: "Beacon ve slotlar: 10 node ile bir saatlik simülasyon"
labels: tür: görev, alan: firmware, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Protokol

### Kart

kart bağımsız

### Ne yapılacak

10 saniyelik turun tamamı simülasyonda çalışır ([sistem şeması](https://github.com/efebasol/rf/blob/main/docs/architecture/README.md), 4. bölüm). Kanal D'de gateway konuşur: beacon, pillilere komut penceresi, sonra beslemelilere anında komut ve ACK'ler. Kanal U'da slave'ler konuşur: önce kendi 70 ms'lik slotları, sonra alarmlar.

Gerçek kristaller kayar. Her sahte cihaza farklı bir saat hatası ver, yoksa simülasyon her zaman tutar ama kart tutmaz.

İki soruya burada karar verip `protokol.md`'ye yaz. S1 yalnızca kendi slotunda uyanıyor, beacon'ı dinlemiyor. Hesaba göre yaklaşık 5 dakikada slotundan kayar, saatini neyle düzeltecek? N 20'yi geçerse S3'te de aynısı olur. Beacon'ı kaçıran node o turda susacak mı, eski saatiyle mi yollayacak?

### Yapılacaklar

- [ ] Turun iki kanaldaki bölümleri ve süreleri tek bir ayar dosyasında
- [ ] Her node'a ±20 ppm'e kadar farklı saat hatası
- [ ] Beacon kaçırma: bir, iki ve üç tur üst üste
- [ ] Slotu olan her node durumunu her turda yolluyor
- [ ] S3 her N beacon'da uyanıyor, kendisine iş varsa komutu bekliyor
- [ ] Bir node kendi slotunda yollarken gateway ona komut yollamıyor
- [ ] Alarm: önce CAD, kanal doluysa rastgele bekleme
- [ ] Radyo-U'nun kaçırma oranı %0 ve %100 iken birer saat: hangi paketler kayboluyor, sistem toparlanıyor mu?
- [ ] Çıktı: her node için yollanan, ulaşan ve çakışan paket sayısı

### Ne zaman bitmiş sayılır

10 node ile bir saatlik simülasyonda slotlarda sıfır çakışma. Beslemeli alıcıya giden komut kayıpsız durumda en geç 1 saniyede ulaşıyor.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#28, #30, #32

### Öncelik

Orta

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

10 saniyelik turun tamamı simülasyonda çalışır: beacon, komut penceresi, 10 slot, sonra alarmlar ve anında komutlar ([sistem şeması](https://github.com/efebasol/rf/blob/main/docs/architecture/README.md), 4. bölüm). Her node saatini beacon'dan ayarlar ve kendi 70 ms'lik slotunda yollar.

Gerçek kristaller kayar. Her sahte cihaza farklı bir saat hatası ver, yoksa simülasyon her zaman tutar ama kart tutmaz. Beacon'ı kaçıran node o turda susacak mı, eski saatiyle mi yollayacak? Buna karar verip `protokol.md`'ye yaz.

### Yapılacaklar

- [ ] Turun dört bölümü ve süreleri tek bir ayar dosyasında
- [ ] Her node'a ±20 ppm'e kadar farklı saat hatası
- [ ] Beacon kaçırma: bir, iki ve üç tur üst üste
- [ ] Komut penceresinde önce beslemeli alıcının, sonra pillilerin komutu
- [ ] Açık bölümde alarm: önce CAD, doluysa rastgele bekleme
- [ ] S1 göndermeden önce beacon'ı dinliyor. S3 her beacon'da uyanıyor, 60 turda bir yolluyor.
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

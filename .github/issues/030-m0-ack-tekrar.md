---
title: ACK, tekrar gönderme ve sıra numarası
labels: tür: görev, alan: firmware, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Protokol

### Kart

kart bağımsız

### Ne yapılacak

Komut yollayan taraf cevap bekler. Cevap gelmezse aynı sıra numarasıyla yeniden yollar, üç denemeden sonra durumu CEVAP YOK yapar. Alan taraf aynı numarayı ikinci kez görünce işi tekrarlamaz, yalnızca cevabı yeniden yollar.

Buradaki en tehlikeli hata, cevabı kaybolan "vanayı aç" komutunun iki kez uygulanması. Numara 65535'ten 0'a dönerken karşılaştırma da bozulabilir. Alan kart resetlenince son gördüğü numarayı unutur, o durumda ne olacağına karar verip `protokol.md`'ye yaz.

Nedenleri: [karar 0006](https://github.com/efebasol/rf/blob/main/docs/decisions/0006-cevap-yok.md) ve [karar 0007](https://github.com/efebasol/rf/blob/main/docs/decisions/0007-paket-basligi-7-bayt.md).

### Yapılacaklar

- [ ] Yollayan: 5 ms sonra başlayan 50 ms'lik cevap penceresi, en çok 3 deneme, aralarda 50–300 ms rastgele bekleme
- [ ] Durumlar: BEKLİYOR, TAMAMLANDI, CEVAP YOK
- [ ] Alan: son sıra numarasını tutuyor, tekrarı ayırt ediyor
- [ ] Numara 65535'ten 0'a dönerken test
- [ ] Alan kart resetlendikten sonraki ilk komut için test
- [ ] %0, %20 ve %50 kayıpta 1000'er komut

### Ne zaman bitmiş sayılır

%20 kayıpta 1000 komutun hiçbiri iki kez uygulanmıyor. Yollayanın TAMAMLANDI dediği her komut gerçekten uygulanmış.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#28, #29, #32

### Öncelik

Yüksek

---
title: Bağlantı kopunca güvenli durum
labels: tür: görev, alan: firmware, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Protokol

### Kart

kart bağımsız

### Ne yapılacak

Gateway kapanırsa ya da kanal bozulursa alıcılar kendi başına kalır. 60 saniye boyunca beacon duymayan alıcı güvenli duruma geçer. Güvenli durum işe göre değişir: bant durur, vana ise kapanabilir ya da olduğu gibi kalabilir. Bu yüzden ayar olmalı.

Beacon geri gelince alıcı kendiliğinden eski işine dönmesin, yoksa bant kimse beklemezken çalışır. Gateway'den yeni komut gelene kadar güvenli durumda kalır. Acil durdurma bunun dışında, kablolu hatta ([karar 0003](https://github.com/efebasol/rf/blob/main/docs/decisions/0003-acil-durdurma-kablolu.md)).

### Yapılacaklar

- [ ] Son beacon'dan 60 saniye sonra güvenli durum
- [ ] Ayar: kapat, aç, olduğu gibi kal
- [ ] Geçince olay paketi (0x05) hazırlanıyor, bağlantı gelince yollanıyor
- [ ] Beacon dönünce yeni komut gelene kadar bekliyor
- [ ] Gateway resetlenince tabloyu ve sıra numaralarını nasıl yeniden kuracağı
- [ ] Test: gateway simülasyonun ortasında kapanıyor, 5 dakika sonra açılıyor

### Ne zaman bitmiş sayılır

Gateway kapanınca bütün alıcılar 60 saniye içinde güvenli durumda. Gateway açılınca sistem elle dokunmadan toparlanıyor, hiçbir alıcı komut almadan harekete geçmiyor.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#30, #31

### Öncelik

Orta

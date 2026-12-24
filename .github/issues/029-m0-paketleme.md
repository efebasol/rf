---
title: Paketleme, açma ve birim testleri
labels: tür: görev, alan: firmware, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Firmware

### Kart

kart bağımsız

### Ne yapılacak

`protokol.md`'deki formatı bayta çeviren ve bayttan geri okuyan kod yazılır. Struct'ı doğrudan belleğe kopyalama: derleyici alanların arasına boşluk koyabilir, bayt sırası da işlemciye göre değişir. Alanları bayt bayt yaz.

Açma tarafına havadan her şey gelebilir: yarım paket, başka birinin paketi, bozuk uzunluk. Uzunluk baytına güvenip okumak belleğin dışına taşırır, önce gerçek paket boyuyla karşılaştır.

### Yapılacaklar

- [ ] Sekiz paket tipi için paketleme ve açma
- [ ] Üç örnek paket `protokol.md`'deki baytlarla birebir aynı
- [ ] Her tip için 10.000 rastgele paket: paketle, aç, karşılaştır
- [ ] Bozuk girdi: kısa, uzun, bilinmeyen tip, yanlış uzunluk, başka ağ, bilinmeyen sürüm. Hepsi hata kodu döner.
- [ ] Testler bellek denetimi (AddressSanitizer) açıkken çalışıyor

### Ne zaman bitmiş sayılır

Testler GitHub Actions'ta yeşil. 100.000 rastgele bozuk paketin hiçbirinde çökme ya da bellek hatası yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#27, #30

### Öncelik

Yüksek

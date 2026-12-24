---
title: Paket formatını protokol.md'ye yaz
labels: tür: doküman, alan: protokol
milestone: M0 Protokol bilgisayarda
milestone_desc: Protokol kart beklenmeden, bilgisayarda sahte radyoyla yazılıp sınanır. M1–M3 ile aynı anda yürür. Kapı: #32, ondan önce #27–#31 biter.
---
### Alan

Protokol

### Kart

kart bağımsız

### Ne yapılacak

Paket formatı şu an yalnızca çizimde duruyor ([sistem şeması](https://github.com/efebasol/rf/blob/main/docs/architecture/README.md), 7. bölüm). Koda başlamadan önce `docs/architecture/protokol.md` dosyasına yazılır. Metin dosyasında her değişiklik commit'te satır satır görünür, çizimde görünmez.

Dosyayı okuyan biri sana hiçbir şey sormadan bir paketi elle açabilmeli. Bu yüzden her alanın boyu, sırası, önce hangi baytın geldiği ve alabileceği en büyük değer yazılı olmalı. Örnek paketler #29'daki testlerde kullanılacak, baytları kesin olsun.

### Yapılacaklar

- [ ] Başlığın 7 baytı, bit bit: tip, bayraklar, ağ, hedef, kaynak, sıra numarası, sürüm, uzunluk
- [ ] Sekiz paket tipi: alanlar, toplam boy, kim yollar, hangi kanaldan ve turun neresinde gider
- [ ] Kayıt, olay, komut ve sonuç kodları
- [ ] Geçersiz pakette ne yapılır: kısa paket, bilinmeyen tip, yanlış uzunluk, başka ağ, bilinmeyen sürüm
- [ ] Süreler tek tabloda: tur, komut penceresi, slot, ACK bekleme, deneme sayısı
- [ ] Çizimin açık bıraktığı üç nokta: S1'in düzenli verisine ACK gidiyor mu ve ayar değişikliği S1'e hangi paketle ulaşıyor, Radyo-D komut cevabı beklerken gelen alarma ACK ne zaman yollanıyor, 50 ms'lik cevap penceresi paketin başlamasına mı bitmesine mi bakıyor
- [ ] Çizimdeki üç örnek paket hex olarak

### Ne zaman bitmiş sayılır

Dosyayı ilk kez okuyan biri (arkadaşın ya da bir ajan) üç örnek paketi elle, hatasız açıyor.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#28, #29

### Öncelik

Yüksek

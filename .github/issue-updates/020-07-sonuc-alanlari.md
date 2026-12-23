---
issue: 20
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Gerber üreticiye gitmeden önceki son kontrol. Kart üretildikten sonra bulunan her hata ya tel ya da yeni sipariş demek. ERC/DRC'nin istisnasız temiz olması, footprint'lerin gerçek parçalarla 1:1 karşılaştırılması ve A1'in pad sırasının ölçülmüş olması bu yüzden şart.

### Yapılacaklar

- [ ] ERC ve DRC istisnasız temiz
- [ ] Serigrafi: kart adı, revizyon, tarih, RF1/RF2, her header'ın pin adları, "Antensiz gönderme yapma"
- [ ] Şemada başlık bloğu ve revizyon dolu
- [ ] USB-C footprint'i satın alınacak parçanın çizimiyle aynı
- [x] A1'in USB pad'leri multimetreyle ölçüldü: 1 GND, 2 D+, 3 D−, 4 VBUS. Sembol buna göre düzeltildi (#25).
- [ ] 1:1 kâğıt çıktı, parçalar ve sökülmüş ST-Link kartı üstünde denendi
- [ ] `pinmap.md` şemayla aynı (#17)
- [ ] Gerber en son alındı ve görüntüleyicide kontrol edildi

### Ne zaman bitmiş sayılır

Bütün kutular işaretli, gerber üreticiye gönderilmeye hazır.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17, #19, #21

### Öncelik

Orta

---
issue: 20
title: "[M1-14] Son kontrol ve üretim dosyaları"
milestone: M1 — Hardware Design
labels_add: öncelik: kritik
labels_remove: öncelik: orta
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Gerber üreticiye gitmeden önceki son kontrolü yapmak ve üretim dosyalarını hazırlamak. Kart üretildikten sonra bulunan her hata ya tel ya da yeni sipariş demek.

### Yapılacaklar

- [ ] `python3 tools/kicad_check.py devboard --production` temiz, istisnalar tek tek gözden geçirildi
- [ ] Serigrafi: kart adı, revizyon, tarih, RF1/RF2, her header'ın pin adları, "Antensiz gönderme yapma"
- [ ] Şemada başlık bloğu ve revizyon dolu
- [ ] USB-C footprint'i kullanılacak parçanın çizimiyle aynı
- [x] A1'in USB pad'leri multimetreyle ölçüldü: 1 GND, 2 D+, 3 D−, 4 VBUS. Sembol buna göre düzeltildi (#25).
- [ ] 1:1 kâğıt çıktı, parçalar ve sökülmüş ST-Link kartı üstünde denendi
- [ ] `pinmap.md` şemayla aynı (#17)
- [ ] Üretim dosyaları `production/revB/` altına alındı, gerber görüntüleyicide kontrol edildi
- [ ] `bom.csv` içinde MPN'i boş satır yok

### Kritik noktalar

- Gerber en son alınır. Sonradan çizim değişirse bütün dosyalar yeniden üretilir.
- Üretim çıktıları gönderildikten sonra değişmez. Sonra bulunan hata `errata.md`'ye yazılır.

### Referanslar

- [hardware/README.md](https://github.com/efebasol/rf/blob/main/hardware/README.md), Üretim ve revizyon
- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 5. bölüm, Bitirmeden

### Kabul kriterleri

- ERC ve DRC'de hata ya da uyarı yok, kalan her istisnanın gerekçesi yazılı.
- Üretim dosyaları `production/revB/` altında.

### Sonuçlar

Üretim kontrolü raporu ve istisna gerekçeleri.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17, #19, #21

### Öncelik

Kritik

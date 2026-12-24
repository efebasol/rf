---
title: "revB: parça kilidi"
labels: tür: görev, alan: donanım, kart: devboard, rev: B
milestone: M1 revB şema
milestone_desc: Şema, A1 ölçümü ve parça kilidi. Kapı: #25 (A1'in pad sırası ölçülmeden footprint kesinleşmez) ve #33 (parçalar kilitlenmeden yerleşime geçilmez).
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Yerleşime geçmeden önce karttaki her parça kesinleşir: tam kodu, kılıfı, satıcısı ve stok durumu. revA'da CH340N ile USB-C konnektörü çizim bittikten sonra bulunamadı, şema iki kez değişti. Parça sonradan değişirse footprint'i ve çevresindeki yollar da değişir.

Konnektörlerde aynı isimle satılan parçaların bacakları farklı olabiliyor. Footprint'i satın alacağın parçanın çizimiyle karşılaştır, kütüphanedeki adına güvenme.

### Yapılacaklar

- [ ] Her satırda üretici kodu, kılıf, satıcı bağlantısı, stok ve fiyat
- [ ] Stoku az olan parça için aynı kılıfta bir yedek
- [ ] USB-C, SMA, butonlar ve header'larda footprint, satın alınacak parçanın çizimiyle aynı
- [ ] FE1.1S'in hangi sürümü geliyor? Rev. B ise 12 ve 28 numaralı pinlerdeki kondansatörler takılmaz.
- [ ] STM32'nin orijinal olduğu satıcıya soruldu
- [ ] Adetler iki karta göre: 4 modül, 4 SMA, 4 anten. Üçüncü kart kararlaştırılırsa adetler artar.
- [ ] revA'da olmayan değerler listede: 33 Ω, 2,7 kΩ %1, 4,7 kΩ, 100 kΩ, 22 pF

### Ne zaman bitmiş sayılır

BOM'da boş satır yok ve bütün footprint'ler gerçek parçayla karşılaştırıldı. Bu issue kapanmadan yerleşime (#18) başlanmaz.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#11, #12, #13, #14, #15, #16, #18, #21

### Öncelik

Yüksek

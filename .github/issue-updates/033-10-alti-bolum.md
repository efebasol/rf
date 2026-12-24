---
issue: 33
title: "[M1-11] Komponent ve footprint doğrulaması"
milestone: M1 — Hardware Design
labels_add: öncelik: kritik
labels_remove: öncelik: yüksek
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Yerleşime geçmeden önce karttaki her parçayı kesinleştirmek. Blok çizilirken seçilen komponentler burada toplu olarak yeniden doğrulanır. Parça sonradan değişirse footprint'i ve çevresindeki yollar da değişir.

### Yapılacaklar

- [ ] Her satırda MPN var, sembolle ve datasheet ile aynı
- [ ] Bütün footprint'ler gerçek parçanın çizimiyle karşılaştırıldı, özellikle USB-C, SMA, butonlar ve header'lar
- [ ] A1'in sembolü ve footprint'i gerçek modülle ve #25'teki ölçümle aynı
- [ ] Bulunabilirlik kontrol edildi, kritik parçaların alternatifi belli
- [ ] FE1.1S'in hangi sürümü geliyor? Rev. B ise 12 ve 28 numaralı pinlerdeki kondansatörler takılmaz.
- [ ] STM32'nin orijinalliği soruldu
- [ ] revA'da olmayan değerler BOM'da: 33 Ω, 2,7 kΩ %1, 4,7 kΩ, 100 kΩ, 22 pF
- [ ] Engineering BOM ile Purchasing BOM aynı parçaları gösteriyor

### Kritik noktalar

- Bu iş bitmeden #18 başlamaz.
- Purchasing BOM özeldir. Satıcı, bağlantı, stok, fiyat ve adet buraya yazılmaz, yalnız kontrolün sonucu yazılır.
- Aynı isimle satılan konnektörlerin bacakları farklı olabilir. Kütüphanedeki ada güvenme.

### Referanslar

- [hardware/README.md](https://github.com/efebasol/rf/blob/main/hardware/README.md), Üretim ve revizyon (MPN alanı)
- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 2. ve 4. bölüm

### Kabul kriterleri

- Engineering BOM'da MPN'i boş satır yok.
- Bütün footprint'ler gerçek parçayla karşılaştırıldı.
- İki BOM kontrol edildi.

### Sonuçlar

MPN kontrolünün çıktısı ve footprint karşılaştırmasının sonucu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#11–#16, #18, #21, #25

### Öncelik

Kritik

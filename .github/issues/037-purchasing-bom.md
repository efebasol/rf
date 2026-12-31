---
title: "[M2-06] Purchasing BOM ve sipariş öncesi kontroller"
labels: tür: görev, alan: donanım, kart: devboard, rev: B, öncelik: yüksek
milestone: M2 — Hardware Bring-up
---
### Alan

Donanım

### Kart

devboard

### Amaç

Siparişten önce Purchasing BOM'u hazırlamak ve satıcıya sorulacak noktaları kapatmak. PCB yerleşimini etkilemediği için #33'ten ayrıldı.

### Yapılacaklar

#### Hesaplanacaklar

- [ ] X3'ün CL'si 6 pF çıkmazsa #14'teki yük kondansatörü hesabı yenilendi

#### Tasarlanacaklar

- [ ] Gelen hub Rev. B ise C8 ve C9 şemada DNP yapıldı. Rev. B'de 12 ve 28 numaralı pinler boştur (NC).

#### Diğerleri

- [ ] Engineering BOM `tools/export_production.py` ile üretildi
- [ ] Purchasing BOM hazırlandı, Engineering BOM ile aynı parçaları gösteriyor
- [ ] X3'ün (RNB32768118, 32,768 kHz) CL'si 6 pF olarak doğrulandı: satıcıya soruldu ya da CL'si belgesinde açıkça yazan bir kristal seçildi
- [ ] Hub'ın (U1) hangi sürümünün geleceği biliniyor
- [ ] STM32'nin (U3) orijinalliği soruldu

### Kritik noktalar

- CL'si 7 pF'ı geçen 32,768 kHz kristal alınmaz. X3'ün belgesi 6 pF yazmıyor, "12pF, 20pF, or specify" diyor.
- X3 başka bir kristalle değişirse footprint'i de yeniden kontrol edilir.
- Purchasing BOM özeldir. Satıcı, bağlantı, stok, fiyat ve satın alınacak komponent adedi buraya yazılmaz, yalnız kontrolün sonucu yazılır.

### Referanslar

- [hardware/README.md](https://github.com/efebasol/rf/blob/main/hardware/README.md), Üretim ve revizyon (MPN alanı)
- X3'ün hesabı: #14, Sonuçlar

### Kabul kriterleri

- İki BOM aynı parçaları gösteriyor.
- X3, U1 ve U3 ile ilgili sorular cevaplandı, gereken değişiklik şemaya işlendi.

### Sonuçlar

İki BOM'un karşılaştırma sonucu ve satıcıdan gelen cevapların özeti.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#12, #14, #20, #21, #33

### Öncelik

Yüksek

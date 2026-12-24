---
issue: 9
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

revB'nin KiCad 10 projesini çizime ve üretime uygun hâle getirmek. Kart sınırı, tasarım kuralları ve net class'lar baştan doğru olursa çizim sırasında DRC ile uğraşılmaz.

### Yapılacaklar

- [x] `hardware/devboard` içindeki revA şemasını, PCB'yi, `pinmap.md`'yi ve `production/revA`'yı sil. `hardware/lib`'e dokunma.
- [x] Yeni KiCad 10 projesini aç: en fazla 100 × 100 mm, 2 katman
- [x] Tasarım kuralları: hat ve boşluk en az 0,2 mm, via 0,6 / 0,3 mm (JLCPCB standardı)
- [ ] Gerber çıktı yolu `production/revB/gerber/`
- [ ] Eski `via_dangling` ve `label_dangling` istisnaları incelendi, gereksiz olanlar kaldırıldı
- [ ] Projede revA kalıntısı yok: revizyon alanı, istisnalar, eski yollar
- [ ] Net class ve design rules ayarları gözden geçirildi
- [ ] KiCad şemayı ve PCB'yi uyarı vermeden açıyor

### Kritik noktalar

- Sıradaki iş bu proje hazırlığıdır. #10 mimari onayı ayrı yürür. Bu işin kapanması mimari onayı yerine geçmez.
- AI yalnız farkları raporlar, KiCad değişikliklerini Efe yapar.
- X1 ve X2 kristalleri #14'te ele alınır, bu iş onları beklemez.

### Referanslar

- [hardware/README.md](https://github.com/efebasol/rf/blob/main/hardware/README.md), Üretim ve revizyon
- [Devboard · B7–B8](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)

### Kabul kriterleri

- Proje KiCad 10'da hatasız açılıyor.
- Gerber yolu revB'yi gösteriyor, açıklanmamış istisna yok.
- ERC ve DRC boş projede temiz.

### Sonuçlar

ERC/DRC raporu ve kalan istisnaların gerekçesi.

_Kapatılırken doldurulacak_

### İlgili commit'ler

- 0565f83 devboard revB: revA dosyaları silindi, boş proje kuruldu (#9)

### Bağlı issue'lar

#10, #14

### Öncelik

Orta

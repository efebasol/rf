---
issue: 9
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

revA'nın dosyaları repodan kaldırılır, revB için boş bir KiCad 10 projesi kurulur. Kart sınırı, tasarım kuralları ve net sınıfları en baştan ayarlanır ki çizim sırasında DRC ile uğraşılmasın. revA'ya `devboard-revA` etiketiyle ulaşılır. Sonraki bütün şema ve layout issue'ları bu projeye bağlı.

Kaynak: [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf).

### Yapılacaklar

- [x] `hardware/devboard` içindeki revA şemasını, PCB'yi, `pinmap.md`'yi ve `production/revA`'yı sil. `hardware/lib`'e dokunma.
- [x] Yeni KiCad 10 projesini aç: en fazla 100 × 100 mm, 2 katman
- [x] Tasarım kuralları: hat ve boşluk en az 0,2 mm, via 0,6 / 0,3 mm (JLCPCB standardı)
- [ ] revA'daki X1, X2 ve ortak kütüphane parçalarını kullan

### Ne zaman bitmiş sayılır

KiCad'de proje hatasız açılıyor, tasarım kuralları ayarlı, revA dosyaları repoda yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

- 0565f83 devboard revB: revA dosyaları silindi, boş proje kuruldu (#9)

### Bağlı issue'lar

#10

### Öncelik

Düşük

---
issue: 17
replace_body: true
milestone: M1 revB şema
milestone_desc: Şema ve A1 ölçümü. Kapı: #25 (A1'in pad sırası ölçülmeden footprint kesinleşmez).
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Şemadaki her MCU pininin nereye gittiğini yazan `pinmap.md` hazırlanır. Firmware bu dosyaya bakarak yazılacak, şema ile dosya farklıysa kod yanlış pini sürer. Şema bitince son kontrol olarak yapılır, çizimde pin değişirse güncellenir.

### Yapılacaklar

- [ ] [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 3. bölümdeki tabloları `hardware/devboard/docs/pinmap.md`'ye taşı
- [ ] Kural: iki DIO1 ile kullanıcı butonunun pin numaraları farklı kalsın (şu an 1, 10 ve 5)
- [ ] Çizimde pin değişirse burayı güncelle

### Ne zaman bitmiş sayılır

`pinmap.md` şemadaki her pinle birebir aynı.

### Bağlı issue'lar

#15, #16, #20

### Öncelik

Düşük

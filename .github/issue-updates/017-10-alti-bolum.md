---
issue: 17
title: "[M1-10] Pinmap doğrulaması"
milestone: M1 — Hardware Design
labels_add: öncelik: orta
labels_remove: öncelik: düşük
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Şemadaki her MCU pininin nereye gittiğini doğrulamak ve `pinmap.md` dosyasına yazmak. Firmware bu dosyaya bakarak yazılacak, şema ile dosya farklıysa kod yanlış pini sürer.

### Yapılacaklar

- [ ] [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 3. bölümdeki tabloları `hardware/devboard/docs/pinmap.md`'ye taşı
- [ ] Şemadaki her pin dosyayla karşılaştırıldı
- [ ] Kural: iki DIO1 ile kullanıcı butonunun pin numaraları farklı kalsın (şu an 1, 10 ve 5)
- [ ] JP1 ve JP2'nin pull-up ve GND bağlantısı pinmap'te yazılı
- [ ] Çizimde pin değişirse burayı güncelle

### Kritik noktalar

- Karşılaştırma şemadan alınan netlist ile yapılır, gözle değil.
- Rol tablosu #23'te. Jumper yok 0, takılı 1 demektir ve bunlar mantıksal değerlerdir: jumper pini GND'ye çektiği için takılıyken GPIO düşük okunur.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 3. bölüm

### Kabul kriterleri

- `pinmap.md` şemadaki her pinle birebir aynı.

### Sonuçlar

Pin karşılaştırmasının çıktısı.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#14, #15, #16, #20

### Öncelik

Orta

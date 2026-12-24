---
issue: 17
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Şemadaki her MCU pininin nereye gittiğini doğrulamak ve B4/B5’ten üretilen `pinmap.md` ile karşılaştırmak. Firmware bu dosyaya bakarak yazılacak, şema ile dosya farklıysa kod yanlış pini sürer.

### Yapılacaklar

- [ ] `python3 tools/pinmap.py --check` başarılı
- [ ] Şemadaki her pin dosyayla karşılaştırıldı
- [ ] Kural: iki DIO1 ile kullanıcı butonunun pin numaraları farklı kalsın (şu an 1, 10 ve 5)
- [ ] JP1 ve JP2'nin pull-up ve GND bağlantısı pinmap'te yazılı
- [ ] Pin değişirse B4/B5 güncellenip `python3 tools/pinmap.py` çalıştırıldı

### Kritik noktalar

- Karşılaştırma şemadan alınan netlist ile yapılır, gözle değil.
- Rol tablosu B7’de. Jumper yok 0, takılı 1 demektir ve bunlar mantıksal değerlerdir: jumper pini GND'ye çektiği için takılıyken GPIO düşük okunur.

### Referanslar

- [Pin tablosu](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) · [Devboard · B4–B5](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)

### Kabul kriterleri

- `pinmap.md` şemadaki her pinle birebir aynı.

### Sonuçlar

Pin karşılaştırmasının çıktısı.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#14, #15, #16, #20

### Öncelik

Orta

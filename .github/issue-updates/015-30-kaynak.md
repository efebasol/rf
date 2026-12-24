---
issue: 15
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Kartın asıl işi olan iki Ra-01SH (SX1262) modülünü çizmek: SPI ve kontrol hatları, besleme ve anten çıkışı. Akım ölçme jumper'ı ve boş kondansatör/ESD yerleri ilk kartta ölçüm yapabilmek için konur.

### Yapılacaklar

- [ ] SCK, MISO, MOSI, NSS, RST, BUSY, DIO1 tablodaki pinlere
- [ ] Modülün 5 (TXEN), 7 (DIO2), 8 (DIO3) ve 11 (RXEN) numaralı pinleri hiçbir yere bağlanmaz
- [ ] NSS'e 10 kΩ pull-up. SCK, MOSI ve MISO'ya 33 Ω seri direnç.
- [ ] Her modüle 10 µF + 100 nF, yanına 47 µF için boş yer
- [ ] Besleme hattına akım ölçme jumper'ı, RF1 3V3 ve RF2 3V3 test noktaları
- [ ] Pi ağı: seri 0 Ω takılı, paraleller boş. Antene ESD diyodu (0,5 pF altı) için boş yer.
- [ ] 2 × SMA

### Kritik noktalar

- Anten anahtarını SX1262 kendisi çevirir (TXEN modülün içinde DIO2'ye bağlı).
- İki DIO1 ile kullanıcı butonunun pin numaraları farklı kalır, yoksa kesmeleri çakışır.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Pin tablosu](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/pinmap.md) · [Devboard · B4–B5](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- [Ra-01SH datasheet](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf)

### Kabul kriterleri

- İki radyo şemada, pinler pin tablosuyla aynı.
- ERC'de bu bloğa ait hata yok.

### Sonuçlar

ERC sonucu ve pin karşılaştırması.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#17, #33

### Öncelik

Yüksek

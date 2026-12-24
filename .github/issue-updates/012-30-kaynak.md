---
issue: 12
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Bilgisayardan gelen tek USB hattını bölen FE1.1S hub'ını çizmek: bir port CH340G'ye (log), bir port A1'e (ST-Link) gider. Hub bu kartta ilk kez deneniyor. Çalışmazsa kart kullanılabilsin diye USB-C'yi doğrudan CH340G'ye bağlayan 0 Ω'luk atlama yolu da konur.

### Yapılacaklar

- [ ] Tablodaki bütün pinler: Y1 12 MHz (yük kondansatörü yok), REXT 2,7 kΩ %1, XRSTJ/VBUSM/BUSJ ayrı ayrı 100 kΩ ile pin 21'e, OVCJ pin 21'e, VDD5/VD33/VD18 kondansatörleri
- [ ] Pin 21 (hub'ın 3,3 V'u) kartın +3V3 hattına **bağlanmaz**
- [ ] Port 2 → A1: 8 DM2 → A1 3 (D−), 9 DP2 → A1 2 (D+). Port 1 → CH340G. Port 1 ile 2 yer değiştirebilir, D+ ile D− değiştiremez.
- [ ] Hub atlama: altı 0 Ω yeri. USB-C ile hub arası ve hub ile CH340G arası takılı, USB-C ile CH340G arası boş.
- [ ] Hub'ın 3,3 V'u için test noktası

### Kritik noktalar

- Hub'ın Rev. B'si gelirse pin 12 ve 28'deki kondansatörler takılmaz.
- A1 tarafında #25'te ölçülen pad sırası geçerli.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Devboard · B3](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf), 3. sayfa
- Sembol `Interface_USB:FE1.1s`, footprint `SSOP-28_3.9x9.9mm_P0.635mm`

### Kabul kriterleri

- Hub ve atlama dirençleri şemada, B3 ile aynı.
- ERC'de bu bloğa ait hata yok.

### Sonuçlar

ERC sonucu ve pin karşılaştırması.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#11, #13, #14, #25, #33

### Öncelik

Yüksek

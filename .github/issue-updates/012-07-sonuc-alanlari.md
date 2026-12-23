---
issue: 12
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Bilgisayardan gelen tek USB hattını ikiye bölen FE1.1S hub'ı çizilir: bir port CH340G'ye (log), bir port A1'e (ST-Link) gider. Hub bu kartta ilk kez deneniyor. Çalışmazsa kart çöpe gitmesin diye USB-C'yi doğrudan CH340G'ye bağlayan 0 Ω'luk atlama yolu da şemaya konur.

Pin tablosu [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 4. bölümde, çizimi [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf) 3. sayfada. Sembol `Interface_USB:FE1.1s`, footprint `SSOP-28_3.9x9.9mm_P0.635mm`.

Not: Hub'ın Rev. B'si gelirse pin 12 ve 28'deki kondansatörler takılmaz.

### Yapılacaklar

- [ ] Tablodaki bütün pinler: Y1 12 MHz (yük kondansatörü yok), REXT 2,7 kΩ %1, XRSTJ/VBUSM/BUSJ ayrı ayrı 100 kΩ ile pin 21'e, OVCJ pin 21'e, VDD5/VD33/VD18 kondansatörleri
- [ ] Pin 21 (hub'ın 3,3 V'u) kartın +3V3 hattına **bağlanmaz**
- [ ] Port 2 → A1 (ST-Link modülü): 8 DM2 → A1 3 (D−), 9 DP2 → A1 2 (D+). Port 1 → CH340G. Port 1 ile 2 yol kolaylığına göre yer değiştirebilir, D+ ile D− değiştiremez.
- [ ] Hub atlama: altı 0 Ω yeri. USB-C ile hub arası ve hub ile CH340G arası takılı, USB-C ile CH340G arası boş.
- [ ] Hub'ın 3,3 V'u için test noktası

### Ne zaman bitmiş sayılır

Hub ve atlama dirençleri şemada, listenin 4. bölümüyle aynı. ERC'de bu bloğa ait hata yok.

### Ölçüm sonuçları

_Kapatılırken doldurulacak_

### Test çıktıları

_Kapatılırken doldurulacak_

### İlgili commit'ler

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#11, #13, #14, #25

### Öncelik

Yüksek

---
issue: 11
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Kartın tek güç ve veri girişi olan USB-C'yi, ESD korumasını, sigortayı ve 5 V'tan 3,3 V üreten LDO'yu çizmek. Hub, CH340G, MCU ve radyolar bu bloktan beslendiği için önce güç bütçesi hesaplanır, sonra çizilir.

### Yapılacaklar

- [ ] Güç bütçesi: tipik ve en yüksek eşzamanlı yük, iki radyonun aynı anda TX yaptığı durum dahil
- [ ] USB kaynağının verebileceği akım ile en yüksek yük karşılaştırıldı
- [ ] LDO kayıp gücü ve junction temperature hesabı
- [ ] Transient response, protection ve power margin değerlendirildi
- [ ] USB-C 16 pin: VBUS (A4, A9, B4, B9) F1 üzerinden +5V'a. GND ve gövde GND'ye. SBU boş.
- [ ] CC1 ve CC2'ye ayrı ayrı 5,1 kΩ GND'ye
- [ ] USBLC6-2SC6: D− 1-6, D+ 3-4, 2 GND, 5 VBUS. Konnektörün dibinde. İki kanal aynı, yol kolaylaşıyorsa yer değiştirebilirler.
- [ ] F1: 0,75 A tutma akımlı resetlenebilir sigorta, güç bütçesiyle karşılaştırıldı
- [ ] LDL1117S33R: 1 GND, 2 çıkış (+3V3, sırt pad'i de çıkış), 3 giriş (+5V). Giriş ve çıkışa 10 µF.
- [ ] 5V ve 3V3 test noktaları

### Kritik noktalar

- Her varsayım ilgili datasheet'e bağlanır. Listedeki akım değerleri tahmindir.
- Fiziksel ölçümler #22'de yapılır. Hesap ile ölçüm ayrı yazılır.
- CC dirençleri olmazsa bazı bilgisayarlar ve USB-C adaptörler 5 V vermez.
- Komponenti Efe seçer. Seçerken datasheet, bulunabilirlik, maliyet, symbol ve footprint uyumu birlikte kontrol edilir. MPN sembole yazılır, satıcı ve fiyat bu issue'ya yazılmaz.

### Referanslar

- [Devboard · B2–B3](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw) · [Devboard · B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)
- [şema PDF'i](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-semalar.pdf)
- [LDL1117](https://www.st.com/en/power-management/ldl1117.html)

### Kabul kriterleri

- Güç bütçesi yazılı, her satırın kaynağı var ve seçilen LDO ile sigorta buna uyuyor.
- Blok şemada ve listeyle aynı. ERC'de bu bloğa ait hata yok.

### Sonuçlar

Güç bütçesi tablosu (hesap), datasheet bağlantıları, ERC sonucu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#12, #22, #33

### Öncelik

Yüksek

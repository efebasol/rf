---
issue: 22
title: "[M2-02] Montaj ve temel elektriksel kontroller"
milestone: M2 — Hardware Bring-up
labels_add: öncelik: kritik
labels_remove: öncelik: yüksek
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Tek kartı blok blok dizip her bloğu ölçerek doğrulamak. Hepsi birden dizilirse bir kısa devrenin ya da yanlış footprint'in hangi blokta olduğu bulunamaz. Sıra: güç → USB → log → MCU → radyolar.

### Yapılacaklar

- [ ] Boş kartta 5V-GND ve 3V3-GND arasında kısa devre yok
- [ ] USB-C, F1, LDO, hub ve CH340G dizildi. 5V, 3V3 ve hub'ın 3,3 V'u ölçüldü.
- [ ] Bilgisayarda hub (1A40:0101) ve CH340 (1A86:7523) görünüyor
- [ ] CH340G loopback (TXD ile RXD köprülü) çalışıyor
- [ ] MCU dizildi. BOOT basılıyken RESET sonrası bootloader CH340G üzerinden cevap veriyor.
- [ ] RF1 ve RF2 modülleri dizildi, besleme gerilimleri ölçüldü
- [ ] Boşta akım ve LDO sıcaklığı ölçüldü, #11'deki hesapla yan yana yazıldı

### Kritik noktalar

- Antensiz gönderme yok. İki anten aynı karttayken güç −9 dBm'de kalır.
- Yük altındaki TX akımı radyo sürücüsü çalışınca ([M2-05]) ölçülüp buraya bağlanır.
- İkinci kart ve menzil testi bu işin şartı değildir.
- A1'in montajı #26'da, ilk program #23'te.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 8. bölüm (ikinci kart adımı kapsam dışı)

### Kabul kriterleri

- Tek kartta bütün beslemeler ölçüldü ve beklenen aralıkta.
- Hub ve CH340G bilgisayarda görünüyor, MCU'nun bootloader'ı cevap veriyor.

### Sonuçlar

Ölçüm tablosu: beklenen (hesap) ve ölçülen değerler ayrı sütunlarda.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#11, #21, #23, #26

### Öncelik

Kritik

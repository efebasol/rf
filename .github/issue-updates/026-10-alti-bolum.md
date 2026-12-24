---
issue: 26
title: "[M2-04] ST-Link montajı ve debug doğrulaması"
milestone: M2 — Hardware Bring-up
labels_add: öncelik: orta
labels_remove: öncelik: yüksek
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

#25'te test edilip pinleri ölçülen ST-Link modülünü (A1) karta lehimlemek, SWD jumper'larını takmak ve debug'ı doğrulamak. MCU'nun çalıştığı görüldükten sonra yapılır. Böylece bir sorun çıkarsa A1'den mi karttan mı geldiği ayrılabilir.

### Yapılacaklar

- [ ] Kart kristalli yüzü alta gelecek şekilde düz oturuyor
- [ ] MP yarıkları üstten lehimlendi
- [ ] 1-9 numaralı pad'ler ana kartın arkasından, deliklerden lehimlendi
- [ ] 10 (CLK) ve 11 (DIO) telle bağlandı
- [ ] Bağlantılar ve komşu pad'ler arası kısa devre kontrol edildi
- [ ] SWD jumper'ları takıldı
- [ ] Bilgisayar ST-Link'i (0483:3748) görüyor
- [ ] CubeIDE'den debug açılıyor, çip kimliği 0x410, breakpoint'te duruyor

### Kritik noktalar

- Klonun firmware'i güncellenmez.
- Harici ST-Link jumper'lar takılıyken bağlanmaz.
- A1 bozulursa MCU tarafına harici ST-Link takılabilir, program CH340G üzerinden de yüklenir.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 1. ve 8. bölüm

### Kabul kriterleri

- A1 ana karta takılı hâldeyken karttaki STM32'yi programlıyor ve debug edebiliyor.

### Sonuçlar

Debug oturumunun çıktısı (çip kimliği) ve kısa devre kontrolü.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#22, #23, #25

### Öncelik

Orta

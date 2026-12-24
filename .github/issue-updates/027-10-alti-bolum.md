---
issue: 27
title: "[M3-01] P2P paket formatı"
milestone: M3 — P2P Communication
replace_body: true
---
### Alan

Protokol

### Kart

kart bağımsız

### Amaç

RF1 ile RF2 arasındaki temel P2P haberleşmenin paket formatını kesinleştirmek. Formatı okuyan biri başka bir şey sormadan bir paketi elle açabilmeli.

### Yapılacaklar

- [ ] Alanlar ve boyları: kaynak ve hedef adresi, packet type, sequence number, payload length, payload, CRC
- [ ] Byte order
- [ ] CRC türü ve kapsadığı alanlar
- [ ] Data ve ACK paketlerinin yapısı
- [ ] Geçersiz pakette ne yapılır: kısa paket, bilinmeyen tip, yanlış uzunluk, başka adres
- [ ] Byte byte yazılmış örnek paketler, #29'daki testlerde kullanılacak
- [ ] Formatın yazılacağı yer Efe ile kararlaştırıldı

### Kritik noktalar

- Çizimdeki eski 7 byte'lık başlık taslaktır, bağlayıcı değildir.
- Beacon, slot, iki kanal ve çoklu node paketleri bu işin kapsamında değil.

### Referanslar

- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), D1 ve D2

### Kabul kriterleri

- Her alanın boyu, sırası ve alabileceği değerler yazılı.
- İlk kez okuyan biri örnek paketleri elle, hatasız açıyor.

### Sonuçlar

Kesinleşen format ve örnek paketler.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#29, #30

### Öncelik

Yüksek

---
issue: 29
title: "[M3-02] Packet encoding, decoding ve unit test"
milestone: M3 — P2P Communication
replace_body: true
---
### Alan

Firmware

### Kart

kart bağımsız

### Amaç

#27'deki formatı byte'a çeviren ve byte'tan geri okuyan kodu taşınabilir C ile yazmak ve bilgisayarda sınamak. Kart beklenmeden yapılabilir.

### Yapılacaklar

- [ ] Data ve ACK paketleri için encoding ve decoding
- [ ] CRC hesabı, bilinen bir test vektörüyle doğrulandı
- [ ] #27'deki örnek paketler byte byte aynı
- [ ] Rastgele paketler: paketle, aç, karşılaştır
- [ ] Bozuk girdi: kısa, uzun, bilinmeyen tip, yanlış uzunluk, hatalı CRC. Hepsi hata kodu döner.
- [ ] Testler bellek denetimi (AddressSanitizer) açıkken bilgisayarda çalışıyor

### Kritik noktalar

- Struct doğrudan belleğe kopyalanmaz: derleyici boşluk koyabilir, byte order işlemciye göre değişir. Alanlar byte byte yazılır.
- Uzunluk alanına güvenip okuma, önce gerçek paket boyuyla karşılaştır.
- Kod STM32 HAL'e bağlanmaz.

### Referanslar

- #27
- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), C2

### Kabul kriterleri

- Bütün unit testler geçiyor.
- Bozuk paketlerin hiçbirinde çökme ya da bellek hatası yok.

### Sonuçlar

Test programının çıktısı ve kullanılan komut.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#27, #30

### Öncelik

Yüksek

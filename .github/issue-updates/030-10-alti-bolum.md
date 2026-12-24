---
issue: 30
title: "[M3-03] ACK, timeout, retry ve duplicate detection"
milestone: M3 — P2P Communication
replace_body: true
---
### Alan

Firmware

### Kart

kart bağımsız

### Amaç

Gönderen tarafın ACK beklemesini, gelmezse aynı sequence number ile yeniden denemesini, alan tarafın da aynı paketi ikinci kez işlememesini sağlamak. En tehlikeli hata, ACK'i kaybolan bir komutun iki kez uygulanması.

### Yapılacaklar

- [ ] Timeout, veri TX'i tamamlanınca başlıyor ve dinamik hesaplanıyor: turnaround + processing + ACK Time on Air + margin
- [ ] ACK Time on Air aktif SF, BW, CR, preamble, beklenen ACK boyu ve ilgili PHY ayarlarından hesaplanıyor
- [ ] Deneme sayısı ve backoff ayarlanabilir
- [ ] Gönderen durumları: bekliyor, tamamlandı, cevap yok
- [ ] Alan taraf tekrarı ayırt ediyor: paketi yeniden işlemiyor, ACK'i yeniden yolluyor
- [ ] Sequence number başa dönerken test
- [ ] Alan taraf resetlendikten sonraki ilk paket için davranış kararlaştırıldı ve test edildi
- [ ] Duplicate detection ve timeout hesabı bilgisayarda unit test ile sınandı

### Kritik noktalar

- Eski 50 ms'lik pencere evrensel sabit değildir, kullanılmaz.
- ACK kaybolmuş olabilir: "cevap yok", komutun uygulanmadığı anlamına gelmez.
- Deneme, backoff ve margin değerlerini Efe kararlaştırır.
- Kod STM32 HAL'e bağlanmaz, saat dışarıdan verilir.

### Referanslar

- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), C3 ve D1
- [SX1261/2 datasheet](https://cdn.sparkfun.com/assets/6/b/5/1/4/SX1262_datasheet.pdf), Time on Air

### Kabul kriterleri

- Unit testlerde ACK kaybı, veri kaybı ve tekrar senaryolarında hiçbir paket iki kez işlenmiyor.
- Timeout, en az iki farklı radyo ayarında elle yapılan hesapla aynı.

### Sonuçlar

Unit test çıktısı ve timeout hesap örnekleri.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#27, #29

### Öncelik

Yüksek

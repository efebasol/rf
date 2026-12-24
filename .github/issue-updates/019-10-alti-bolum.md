---
issue: 19
title: "[M1-13] PCB routing"
milestone: M1 — Hardware Design
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

Hatları çizmek. RF ya da USB hattının empedansı tutmazsa menzil düşer ya da USB tanınmaz. Bu yüzden genişlik ve boşluklar routing'den önce üreticinin gerçek stackup bilgisiyle yeniden hesaplanır.

### Yapılacaklar

- [ ] Üreticinin stackup bilgisi alındı (kalınlık, εr, bakır, lak)
- [ ] RF 50 Ω ve USB 90 Ω differential hesabı bu değerlerle yenilendi
- [ ] Referans düzlemi ve kullanılan geometri kaydedildi
- [ ] Net class değişikliği gerekiyorsa Efe'ye bildirildi
- [ ] RF hattı düz, via'sız, 20 mm'den kısa, iki yanda 3-4 mm arayla GND via'sı. Ön hesap: 1,2 mm hat, GND'ye 0,3 mm.
- [ ] USB-C → hub: D+/D− yan yana, 25 mm'den kısa. Ön hesap: 0,4 mm hat, aralarında 0,2 mm, GND'ye 0,2 mm.
- [ ] Hub'ın 2. portu → ST-Link modülü: D+/D− yan yana ve kısa, USB net sınıfı
- [ ] Boş hub atlama dirençleri ana hattın dibinde
- [ ] Alt katman GND'si bölünmesin, 3V3 hattı SPI'ın altındaki GND'yi kesmesin
- [ ] 33 Ω'lar süren tarafta: SCK ve MOSI MCU'nun, MISO modülün dibinde. Modülün altından hat geçmesin.
- [ ] Ölçüm header'larında yan dal yok, hat pad'den geçip devam eder
- [ ] NRST kondansatörü 7 numaralı bacağın dibinde
- [ ] Pad içinde via yok

### Kritik noktalar

- Ön hesap değerleri kesin değildir, stackup hesabı onların yerine geçer.
- Şimdilik controlled impedance hizmeti alınmayacak.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 5. bölüm ve Kaynaklar (ön hesabın varsayımları)

### Kabul kriterleri

- Empedans hesabı stackup kaynağıyla birlikte yazılı.
- Bütün hatlar çizildi, DRC'de hata yok.

### Sonuçlar

Empedans hesabı, kullanılan geometri ve DRC raporu.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#18, #20

### Öncelik

Yüksek

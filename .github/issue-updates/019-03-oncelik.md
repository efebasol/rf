---
issue: 19
replace_body: true
milestone: M2 revB gerber
milestone_desc: Yerleşim, hatlar ve son kontrol. Kapı: #20 (gerber üreticiye gittikten sonraki her hata tel ya da yeni sipariş).
---
### Alan

Donanım

### Kart

devboard

### Ne yapılacak

Hatlar çizilir. RF ya da USB hattının empedansı tutmazsa menzil düşer ya da USB tanınmaz, bu yüzden genişlik ve boşluk değerleri sabit. Alt katmandaki GND bölünmemeli: revA'da 3V3 hattı SPI'ın altındaki GND'yi kesiyordu, bu kartta bu hata tekrarlanmayacak.

### Yapılacaklar

- [ ] RF hattı: 1,2 mm, yanlardaki GND'ye 0,3 mm, düz, via'sız, 20 mm'den kısa, iki yanda 3-4 mm arayla GND via'sı
- [ ] USB-C → hub: D+/D− yan yana, 25 mm'den kısa, 0,4 mm hat, aralarında 0,2 mm, GND'ye 0,2 mm (yaklaşık 90 Ω)
- [ ] Hub'ın 2. portu → ST-Link modülü: D+/D− yan yana ve kısa, USB net sınıfı
- [ ] Boş hub atlama dirençleri ana hattın dibinde
- [ ] Alt katman GND'si bölünmesin, 3V3 hattı SPI'ın altındaki GND'yi kesmesin
- [ ] 33 Ω'lar süren tarafta: SCK ve MOSI MCU'nun, MISO modülün dibinde. Modülün altından hat geçmesin.
- [ ] Ölçüm header'larında yan dal yok, hat pad'den geçip devam eder
- [ ] NRST kondansatörü 7 numaralı bacağın dibinde
- [ ] Pad içinde via yok

### Ne zaman bitmiş sayılır

Bütün hatlar çizildi, DRC'de hata yok, yukarıdaki maddeler sağlanıyor.

### Bağlı issue'lar

#18, #20

### Öncelik

Yüksek

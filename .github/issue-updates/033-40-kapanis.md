---
issue: 33
replace_body: true
check: all
close: completed
---
### Alan

Donanım

### Kart

devboard

### Amaç

Yerleşime geçmeden önce karttaki her parçayı kesinleştirmek. Blok çizilirken seçilen komponentler burada toplu olarak yeniden doğrulanır. Parça sonradan değişirse footprint'i ve çevresindeki yollar da değişir.

### Yapılacaklar

- [ ] Header'lar dışında her satırda MPN var
- [ ] Footprint'ler datasheet'teki ölçülerle karşılaştırıldı, özellikle USB-C, SMA ve butonlar
- [ ] A1'in sembolü ve pin sırası #25'teki ölçümle aynı
- [ ] revA'da olmayan değerler BOM'da: 33 Ω, 2,7 kΩ %1, 4,7 kΩ, 100 kΩ

Purchasing BOM, X3'ün yük kapasitesi, hub sürümü ve STM32'nin orijinalliği "[M2-06] Purchasing BOM ve sipariş öncesi kontroller" issue'suna taşındı.

Parçaların tamamı tek satıcıdan alınacağı için ayrıca bulunabilirlik ve alternatif araştırması yapılmadı, Efe'nin kararı.

### Kritik noktalar

- Bu iş bitmeden #18 başlamaz.
- Purchasing BOM özeldir. Satıcı, bağlantı, stok, fiyat ve satın alınacak komponent adedi buraya yazılmaz.
- Header'lar standart 2,54 mm olduğu için MPN aranmaz.
- A1'in footprint'i 1:1 çıktıyla modül üzerinde denenmedi, Efe'nin kararı. Ölçüleri fotoğraftan alındı, yaklaşık 0,2 mm kayabilir (#25).

### Referanslar

- [hardware/README.md](https://github.com/efebasol/rf/blob/main/hardware/README.md), Üretim ve revizyon (MPN alanı)
- [Devboard · B2–B3 ve B9](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/devboard.excalidraw)

### Kabul kriterleri

- Engineering BOM'da header'lar dışında MPN'i boş satır yok.
- Footprint'ler datasheet ölçüleriyle karşılaştırıldı.

### Sonuçlar

**MPN:** `export_production.py` çalıştırıldı (KiCad 10, PR #60). MPN'i boş kalan yalnız header'lar: J1, J4, J6–J10. ERC: 0 hata, netlist değişmedi.

**Footprint, pad ölçüsü karşılaştırılanlar** (ölçüler mm)

| Parça | Datasheet | Footprint | Sonuç |
|---|---|---|---|
| J2, USB-C | Gövde ayakları 1,1 ve 0,8 | Delikler 1,3 ve 1,0 | Uygun. Üretici daha bol delik öneriyor: 1,7 ve 1,4. Sinyal pad'lerinin yerleri aynı |
| J3, J5, SMA | Delik en az 1,50, aralık 5,08 | 1,50, aralık 5,08 | Uygun |
| SW1–SW3 | Dıştan dışa 5,50, iç aralık 3,40 | 5,60, iç aralık 3,14 | Uygun |
| U3, STM32 | Dıştan dışa 9,70, pad 0,30, aralık 0,50 | 9,80, pad 0,30, aralık 0,50 | Uygun |
| U5, ESD | Pad 0,60 × 1,20, aralık 0,95 | 0,60 × 1,325, aralık 0,95 | Uygun |
| U6, U8, Ra-01SH | Pad aralığı 2,00, iç aralık 13,83 | 2,00, iç aralık 13,60 | Uygun |
| X1, 12 MHz | Pad 1,4 × 1,2, merkezler 2,2 × 1,7 | 1,4 × 1,2, merkezler 2,2 × 1,6 | Uygun |
| X2, 8 MHz | Pad 1,7 × 2,4, iç aralık 2,0 | 1,9 × 2,4, iç aralık 2,2 | Uygun |
| X3, 32,768 kHz | Bacak çapı 0,35, aralık 0,8 ± 0,2 | Delik 0,5, aralık 1,0 | Uygun |
| F1 | 1,80 / 1,80 / 1,00 | Aralık 1,55, genişlik 1,75, uzunluk 1,25 | Uygun görünüyor. Belgenin metninden okundu, hangi sayının hangi ölçü olduğu yorumdur |

**Yalnız kılıf ölçüsü karşılaştırılanlar:** U1 (gövde 10 × 4, aralık 0,635), U2 (gövde 3,9, aralık 1,27), U4 (SOT-223 bacakları pad'lere oturuyor). Belgelerinde okunabilen pad önerisi bulunmadı.

**Tek tek bakılmayanlar:** 0603 ve 1206 direnç, kondansatör, ferrit ve LED'ler. JLCPCB kütüphanesinin standart footprint'leri kullanılıyor.

**Kaynaklar:** [J2](https://atta.szlcsc.com/upload/public/pdf/source/20250731/03E07DD077C195BB97A9E6FB70E47FA1.pdf) · [SMA](https://media.digikey.com/pdf/Data%20Sheets/Molex%20PDFs/SD-73251-220.pdf) · [STM32F103C8](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf), Şekil 56 · [USBLC6-2](https://www.st.com/resource/en/datasheet/usblc6-2.pdf) · [Ra-01SH](https://mm.digikey.com/Volume0/opasdata/d220001/medias/docus/7169/RA-01SH.pdf), s. 13 · [1206L](https://www.farnell.com/datasheets/3767642.pdf)

### Bağlı issue'lar

#11–#16, #18, #21, #25

### Öncelik

Kritik

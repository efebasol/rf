---
issue: 14
---

### Sonuçlar

Buradaki değerler hesaptır, ölçüm ilk kartta yapılacak. Numaralar şemadaki gibi: X2 8 MHz, X3 32,768 kHz.

**Yük kapasitesi:** CL = C/2 + Cs. C iki eş kondansatörden biri, Cs pinlerin ve yolların kaçak kapasitesi.

| Kristal | İstenen CL | Seçilen C | Gereken Cs | Sonuç |
|---|---|---|---|---|
| X2, X50328MSB2GI | 20 pF | 2 × 30 pF | 5 pF | Uygun. ST'nin bacak başına yaklaşık 10 pF tahmini tam 5 pF eder |
| X3, RNB32768118 | 6 pF | 2 × 4,7 pF | 3,65 pF | Uygun. ST'nin verdiği 2-7 pF aralığında |

**Kazanç payı:** gm / (4 × ESR × (2πf)² × (C0 + CL)²), en az 5 olmalı.

| Kristal | ESR | C0 | STM32 gm | Pay |
|---|---|---|---|---|
| X2 | 80 Ω | 7 pF | 25 mA/V | 42 |
| X3 | 40 kΩ | 2 pF | 5 µA/V | 11,5 |

**Sürme gücü**

| Kristal | Sınır | Sonuç |
|---|---|---|
| X2 | 100 µW | OSC_IN'de yaklaşık 1,9 V tepeden tepeye aşılmamalı. Gerçek salınım bilinmiyor, ölçülecek |
| X3 | 1 µW | Salınım 3,3 V olsa bile yaklaşık 0,1 µW, uygun |

**Açık kalanlar**

- X3'ün 6 pF değeri satıcı sayfasından. TROQ'un seri belgesi "12pF, 20pF, or specify" diyor, bu parçanın kodunu yazmıyor. ST, CL'si 7 pF'ı geçen kristali önermiyor.
- 30 pF, ST'nin X2 için önerdiği tipik 5-25 pF aralığının, 4,7 pF de X3 için önerdiği 5-15 pF aralığının biraz dışında. Değerleri kristallerin CL'si belirledi.

**ERC (KiCad 10):** 0 hata. 27 uyarı, karşı tarafı #15 ve #16'da çizilecek net etiketleri.

**Kaynaklar:** [STM32F103C8](https://www.st.com/resource/en/datasheet/stm32f103c8.pdf) bölüm 5.3.6 · [AN2867](https://www.st.com/resource/en/application_note/an2867-oscillator-design-guide-for-stm8afals-and-stm32-microcontrollers-stmicroelectronics.pdf) · [X50328MSB2GI](https://radel.ru/upload/iblock/52d/yjewhvdyfta2p40rj27k2562q496bdrx.pdf) · [TROQ RNB serisi](https://datasheet.lcsc.com/datasheet/pdf/a6beca56e33cd0d240ad5c725199cac6.pdf?productCode=C19173168)

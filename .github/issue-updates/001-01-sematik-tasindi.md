---
issue: 1
check: all
close: completed
---
Şema taşındı ve tamamlandı.

- RF1 ve RF2 blokları `lora_modules.kicad_sch` alt sayfasına alındı (U4, U5).
- MCU, dekuplaj, VDDA filtresi ve VBAT, HSE (X1) ile LSE (X2) kristalleri, NRST/BOOT0/BOOT1, SWD header (J3), USB-C + CH340N + LDL1117S33R ve LED (PC13, R12) yerinde.
- Yeni parçalar ortak kütüphaneye (`rf_jlc`) eklendi: CH340N, LDL1117S33R, RNB32768118, TS-1088-AR02016.
- `pinmap.md` şemaya göre güncellendi.

**ERC:** Kalan ihlaller, layout sırasında bağlanacak serbest GPIO'lar ve bilerek exclude edilen NSS. Bunların dışında hata yok.

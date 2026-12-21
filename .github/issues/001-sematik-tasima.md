---
title: Eski şematiği yeni devboard projesine taşı
labels: tür: görev, alan: donanım, kart: devboard, rev: A
---
Eski `test_board` şematiğindeki bloklar `hardware/devboard/devboard.kicad_sch` içine taşınacak.

## Yapılacaklar
- [ ] RF1 bloğu (Ra-01SH, π ağı, SMA)
- [ ] RF2 bloğu (Ra-01SH, π ağı, SMA)
- [ ] MCU ve dekuplaj, VDDA filtresi, VBAT
- [ ] HSE 8 MHz ve LSE 32,768 kHz kristalleri
- [ ] NRST, BOOT0, BOOT1
- [ ] SWD header (J3)
- [ ] USB-C, CH340N, LDO
- [ ] LED (PC13)

## Dikkat
- Parçalar ortak kütüphaneden gelmeli (`rf_symbols`, `rf_footprints`, `rf_jlc`). Kart klasöründe kütüphane kalırsa commit durur.
- Pin atamaları `hardware/devboard/docs/pinmap.md` dosyasındaki kurala göre yapılır: sabit pinler tabloda yazılı, serbest pinler kart dizilirken seçilir.

## Bitti sayılır
- ERC temiz
- `pinmap.md` şemayla aynı

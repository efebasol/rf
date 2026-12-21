---
title: "Karar: parçalar kartın iki yüzüne de yerleştirilecek"
labels: tür: karar, alan: donanım, kart: devboard, rev: A
---
## Karar
Devboard'da parçalar hem üst (F) hem alt (B) yüze yerleştirilecek.

## Layout'ta göz önünde tutulacaklar
- [ ] Hangi parçaların alt yüze gideceği (ör. test noktaları, dekuplaj kondansatörleri)
- [ ] Alt yüzdeki parçaların dizgisi: üreticide iki yüz dizgi mi, alt yüz elle mi lehimlenecek
- [ ] Alt yüze konan parçaların masaya oturmayı ve montaj deliklerini engellememesi
- [ ] BOM ve pozisyon dosyasında iki yüzün de çıktığının kontrolü (`export_production.py` `--side both` ile üretiyor)

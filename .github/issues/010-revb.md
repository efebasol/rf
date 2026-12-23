---
title: "Karar: revB devboard mimarisi"
labels: tür: karar, alan: donanım, kart: devboard, rev: B
---
Kartın işi protokolü hızlı yazmak. Öncelik sırası: kesilmeyen log, kolay debug, radyo hatlarını ölçebilmek, düşük fiyat.

- Tek STM32F103C8T6, iki Ra-01SH. Node ve gateway rolleri aynı programda çalışır. Menzil testi için ikinci kart dizilir.
- Alt yüze parça konabilir. Modüller, MCU ve konnektörler üstte kalır.
- Bilgisayara yalnızca USB-C gider. Hub (FE1.1S) bunu CH340G'ye (log) ve USB-A yuvasına (klon ST-Link) dağıtır.
- Log USART1 → CH340G. RTT ve F103'ün kendi USB'si kullanılmaz.
- Bu kartta yok: 4 katman, STM32WL/L4, RS485 devresi, pil/şarj, harici PA, kart üstüne ST-Link devresi.
- Riskler ve B planları: [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 1. bölüm.

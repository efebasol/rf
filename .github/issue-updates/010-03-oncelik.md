---
issue: 10
replace_body: true
milestone: M1 revB şema
milestone_desc: Şema ve A1 ölçümü. Kapı: #25 (A1'in pad sırası ölçülmeden footprint kesinleşmez).
---
### Alan

Donanım

### Karar verilecek soru

revB devboard nasıl bir kart olacak: hangi bloklar, debug ve log nasıl yapılacak, neler bu karta konmayacak?

### Seçenekler

Debug için iki seçenek düşünüldü: USB-A yuvasına takılan klon ST-Link dongle'ı ya da sökülmüş klon ST-Link modülünün karta lehimlenmesi. Lehimli modül (A1) seçildi (#25). Riskler ve B planları (hub çalışmazsa, A1'in pad sırası farklı çıkarsa, A1 bozulursa ya da CLK teli koparsa) [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md) 1. bölümde.

### Kısıtlar

En fazla 100 × 100 mm, 2 katman, JLCPCB standartları, düşük fiyat. Türkiye'de bulunabilen parçalar.

### Karar

Kartın işi protokolü hızlı yazmak. Öncelik sırası: kesilmeyen log, kolay debug, radyo hatlarını ölçebilmek, düşük fiyat.

- Tek STM32F103C8T6, iki Ra-01SH. Node ve gateway rolleri aynı programda çalışır. Menzil testi için ikinci kart dizilir.
- Alt yüze parça konabilir. Modüller, MCU ve konnektörler üstte kalır.
- Bilgisayara yalnızca USB-C gider. Hub (FE1.1S) bunu CH340G'ye (log) ve A1'e dağıtır. A1, kasasından ve USB fişinden sökülüp karta lehimlenen klon ST-Link V2 kartı (#25). SWDIO ve SWCLK iki jumper üzerinden MCU'ya gider.
- Log USART1 → CH340G. RTT ve F103'ün kendi USB'si kullanılmaz.
- Bu kartta yok: 4 katman, STM32WL/L4, RS485 devresi, pil/şarj, harici PA, kart üstüne ST-Link devresi çizmek (sökülmüş klon modül lehimlenir).
- Riskler ve B planları: [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 1. bölüm.

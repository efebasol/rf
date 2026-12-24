---
issue: 10
title: "[M1-01] Devboard mimarisini kesinleştir"
milestone: M1 — Hardware Design
labels_add: öncelik: yüksek
replace_body: true
---
### Alan

Donanım

### Kart

devboard

### Amaç

revB'nin hangi bloklardan oluşacağını, debug ve logun nasıl yapılacağını ve bu karta neyin konmayacağını karara bağlamak. Kartın işi protokolü hızlı yazmak. Öncelik sırası: kesilmeyen log, kolay debug, radyo hatlarını ölçebilmek, düşük fiyat.

**Seçenekler:** Debug için USB-A yuvasına takılan klon ST-Link dongle'ı ya da sökülmüş klon ST-Link modülünün karta lehimlenmesi düşünüldü. Lehimli modül (A1) seçildi (#25).

**Karar:**

- Tek STM32F103C8T6, iki Ra-01SH. İlk sürümde iki radyo aynı kartta gateway ve node rollerini üstlenir.
- İlk etapta tek kart monte edilir. İkinci kart ihtiyaca ve bütçeye bağlı.
- Alt yüze parça konabilir. Modüller, MCU ve konnektörler üstte kalır.
- Bilgisayara yalnızca USB-C gider. FE1.1S hub bunu CH340G'ye (log) ve A1'e dağıtır. SWDIO ve SWCLK iki jumper üzerinden MCU'ya gider.
- Log USART1 → CH340G. RTT ve F103'ün kendi USB'si kullanılmaz.
- Bu kartta yok: 4 katman, STM32WL/L4, RS485 devresi, pil ve şarj, harici PA, kart üstüne ST-Link devresi çizmek.

### Yapılacaklar

- [ ] Yukarıdaki kararlar çizimle ve revB listesiyle karşılaştırıldı
- [ ] Çelişen madde kalmadı ya da ayrı bir issue'ya bağlandı
- [ ] Efe mimariyi onayladı

### Kritik noktalar

- En fazla 100 × 100 mm, 2 katman, JLCPCB standartları.
- Riskler ve B planları (hub çalışmazsa, A1 bozulursa ya da CLK teli koparsa) revB listesinin 1. bölümünde.
- Listenin iki kart ve menzil testi notları tek kart kararından önce yazıldı.

### Referanslar

- [revB listesi](https://github.com/efebasol/rf/blob/main/hardware/devboard/docs/revb-devboard-listesi.md), 1. ve 11. bölüm
- [sistem mimarisi](https://github.com/efebasol/rf/blob/main/docs/architecture.excalidraw), A ve B frame'leri

### Kabul kriterleri

- Karar listesi, çizim ve revB listesi aynı mimariyi anlatıyor.
- Kapatma onayı Efe'den geldi.

### Sonuçlar

Efe'nin onayı ve varsa değişen kararlar.

_Kapatılırken doldurulacak_

### Bağlı issue'lar

#9, #11–#16, #25

### Öncelik

Yüksek

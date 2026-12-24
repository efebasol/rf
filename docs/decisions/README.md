# Karar defteri

Projede verilen bütün tasarım ve çalışma kararları burada. Bir şeyin neden öyle olduğunu merak edersen önce bu sayfaya bak. Yeni bir sohbete ya da ajana da ilk bu sayfa okutulur.

## Verilen kararlar

| No | Karar | Durum |
|---|---|---|
| [0001](0001-radyo-modulu-ra-01sh.md) | Radyo modülü Ra-01SH (SX1262, 868 MHz) | kabul |
| [0002](0002-devboard-revb.md) | Devboard revB: bir kartta iki radyo, bilgisayara tek USB-C kablo | kabul |
| [0003](0003-acil-durdurma-kablolu.md) | Acil durdurma LoRa'ya bırakılmaz | kabul |
| [0004](0004-gateway-iki-radyo-iki-kanal.md) | Gateway'de iki radyo, havada iki kanal | kabul, ölçülecek |
| [0005](0005-kanal-u-ve-kanal-d.md) | Kanal U 868,1 MHz, Kanal D 869,5 MHz | kabul, ölçülecek |
| [0006](0006-cevap-yok.md) | Cevap gelmezse durum "CEVAP YOK" | kabul |
| [0007](0007-paket-basligi-7-bayt.md) | Paket başlığı 7 bayt: 2 baytlık sıra numarası ve sürüm alanı | kabul |
| [0008](0008-slave-her-turda-yollar.md) | Slave'ler durumunu her turda yollar | kabul |
| [0009](0009-kimlik-dogrulama-vanadan-once.md) | Kimlik doğrulama bitmeden gerçek vana bağlanmaz | kabul |
| [0010](0010-fhss-faz-4.md) | Frekans atlama (FHSS) Faz 4'te yapılacak | kabul |
| [0011](0011-protokol-once-bilgisayarda.md) | Protokol önce bilgisayarda yazılır (Faz 0, M0) | kabul |
| [0012](0012-tek-ana-sohbet.md) | Proje tek ana sohbetten yönetilir | kabul |

"Ölçülecek" yazan kararlar devboard gelince sınanır. Sonuç farklı çıkarsa yeni bir karar yazılır.

## Açık kararlar

| Soru | Ne zaman kararlaştırılır | Neye bakılacak |
|---|---|---|
| Protokol kodu bu repoda mı duracak, ayrı bir repoda mı? | `firmware/` boşken, yani M0 başlamadan | Bu repo herkese açık ve `firmware/` MIT lisanslı |
| S1 saatini neyle düzeltecek? | M0, #31 | S1 beacon'ı dinlemiyor. 20 ppm'lik iki kristal birbirinden uzaklaşırsa yaklaşık 5 dakikada slotundan kayar. N 20'yi geçerse S3 de kayar. |
| Kaç devboard dizilecek, iki mi üç mü? | M3 | Faz 2'de gateway iki, dört slave dört radyo ister. İki kartta dört radyo var, üç kartta altı. |
| FHSS gelene kadar yedek bir kanal olsun mu? | Faz 1 | 868 bandındaki gürültü ölçümü |
| Faz 3'te paket sayacı kaç bit olacak? | Faz 3'ten önce | Sıra numarası 2 bayt, 10 saniyede bir paketle 7,6 günde başa döner. Kaydedilmiş eski paket o zaman yeniden geçerli olmamalı. |
| FHSS'in kanal planı | Faz 4'ten önce | 863–870 MHz'te kanal sayısı ve doluluk kuralı |
| Node ve gateway'in işlemcisi | M5 | Flash, RAM, pin ihtiyacı, uyku süresi ve akımı |
| Hedef menzil ve hedef pil ömrü | Faz 1 | Menzil testi, akım ölçümü ([gereksinimler](../gereksinimler.md)) |
| Milestone tarihleri | M0 başlarken | Haftada kaç saat ayrılabildiği |

## Yeni karar yazmak

Her karar ayrı bir dosya: `NNNN-kisa-baslik.md`. Yazınca yukarıdaki tabloya bir satır eklenir.

```
# 0001 — Radyo modülü olarak Ra-01SH (SX1262, 868 MHz)
Tarih:
Durum: kabul / değiştirildi (→ 00XX)
Neden:
Alternatifler:
Sonuç / bedeli:
```

- Öneri karar değildir. "Kabul", Efe o kararı tek tek onaylayınca yazılır. Topluca verilen "hepsini yapalım" yetmez.
- Yazılmış karar silinmez. Vazgeçilirse durumu "değiştirildi (→ 00XX)" olur ve yenisi yazılır.
- Karar dosyası nedeni anlatır. Değerin kendisi (pin, frekans, süre) tek bir yerde durur, karar oraya bağlantı verir.

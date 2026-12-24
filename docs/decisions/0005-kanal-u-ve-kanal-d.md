# 0005 — Kanal U 868,1 MHz, Kanal D 869,5 MHz

**Tarih:** 24 Aralık 2026
**Durum:** kabul, devboard'da ölçülecek

**Neden:** Beacon'ı, komutları ve ACK'leri gateway yollar, yani en çok o konuşur. Bu yüzden doluluk sınırı yüksek olan bant ona ayrıldı. Slave 10 saniyede bir kısa paket yollar, %1'lik bant ona yeter.

| Kanal | Kim yollar | Bant | En çok güç | En çok doluluk |
|---|---|---|---|---|
| U, 868,1 MHz | slave'ler | 868,0–868,6 MHz | 25 mW ERP (14 dBm) | %1 |
| D, 869,5 MHz | gateway | 869,4–869,65 MHz | 500 mW ERP (27 dBm) | %10 |

Kaynak: BTK, Frekans Tahsisinden Muaf Telsiz Cihaz ve Sistemlerine İlişkin Teknik Ölçütler, Tablo 1, satır 19 ve 21.

Tek istisna komutun cevabı (CMD_ACK): slave onu komutu duyduğu kanaldan, yani D'den yollar.

**Alternatifler:** Herkes 869,5 MHz'te. Slave'ler de yüksek güç kullanır, hesaba göre menzil 1,6–2 kat artar. 24 Aralık'ta önerildi, seçilmedi.

**Sonuç / bedeli:** Slave'in gücü 14 dBm'de kalır, menzili Kanal U belirler. Her turda yollayan slave SF7'de %0,5–0,6 yer kaplar ve sınırın altında kalır. SF8'de en küçük paket (13 bayt) %0,8, en büyük paket (22 bayt) %1,03 eder. SF9'da en küçüğü bile %1,6'dır. Yani SF8'in üstüne çıkılırsa slave her turda yollayamaz. İki kanaldaki gürültü Faz 1'de ölçülecek.

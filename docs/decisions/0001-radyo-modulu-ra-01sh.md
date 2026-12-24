# 0001 — Radyo modülü olarak Ra-01SH (SX1262, 868 MHz)

**Tarih:** 17 Aralık 2026
**Durum:** kabul

**Neden:** SX1262'de göndermeden önce kanalı dinleyen CAD özelliği var ve çıkış gücü 22 dBm'e kadar çıkıyor. Modül hâlinde alınınca RF katını sıfırdan tasarlamak gerekmiyor. Ra-01SH, 868 MHz sürümü ve Türkiye'de stokta bulundu.

**Alternatifler:**
- STM32WL (radyosu işlemcinin içinde): node için ilk aday. Devboard'da seçilmedi, çünkü işlemciyi, radyoyu ve protokolü aynı anda değiştirince hatanın nereden geldiği bulunamaz.
- Harici güç yükselteci: önce 22 dBm ile gerçek menzil ölçülecek.

**Sonuç / bedeli:** Modülde TCXO yok, DIO3 ayarı yapılmaz. Anten anahtarını SX1262 kendisi çevirdiği için TXEN, RXEN, DIO2 ve DIO3 hiçbir yere bağlanmaz. Pinler: [revB listesi](../../hardware/devboard/docs/revb-devboard-listesi.md), 3. bölüm.

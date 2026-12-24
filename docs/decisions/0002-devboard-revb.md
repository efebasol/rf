# 0002 — Devboard revB: bir kartta iki radyo, bilgisayara tek USB-C kablo

**Tarih:** 23 Aralık 2026
**Durum:** kabul (#10)

**Neden:** Bu kartın işi protokolü hızlı yazmak. Öncelik sırası kesilmeyen log, kolay debug, radyo hatlarını ölçebilmek ve düşük fiyat. İki radyo aynı kartta olunca gateway ve node rolü tek programla masada denenir. Güç, kod yükleme, debug ve log tek kablodan geçer.

**Alternatifler:**
- revA'yı düzeltmek: iptal edildi, `devboard-revA` tag'inde duruyor.
- İki ayrı kart: iki rolü tek kartta denemek daha hızlı olduğu için seçilmedi. Menzil testinde aynı karttan bir tane daha dizilir.
- USB-A yuvasına takılan ST-Link: yerine kasasından sökülmüş modül (A1) karta lehimleniyor.
- RTT ya da F103'ün kendi USB'siyle log: RTT debugger'a bağlı, USB ise reset ve kilitlenmede kopuyor. Kesilmeyen log için CH340G seçildi.

**Sonuç / bedeli:** Karta bir USB hub'ı (FE1.1S) giriyor. Hub çalışmazsa 0 Ω dirençlerle atlanır. İki anten yan yana olduğu için masada güç −9 dBm'i geçmez. Blok şeması [çizimin](../architecture/README.md) D2 bölümünde, ayrıntılar [revB listesinde](../../hardware/devboard/docs/revb-devboard-listesi.md).

# 0006 — Cevap gelmezse durum "CEVAP YOK"

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Neden:** Üç denemede cevap gelmeyince durum "BAŞARISIZ" yazılıyordu. Oysa çoğu zaman komut yerine ulaşmış, yalnızca cevabı kaybolmuş olur. Her yönde %20 kayıpta üç denemenin hiçbirinde cevap gelmeme olasılığı %4,7. Bu durumların %83'ünde komut en az bir kez ulaşmıştır. "BAŞARISIZ" yazan sisteme güvenen biri vanayı kapalı sanır.

**Alternatifler:** Deneme sayısını artırmak. Olasılığı düşürür ama belirsizliği kaldırmaz.

**Sonuç / bedeli:** PLC tarafında üç durum var: BEKLİYOR, TAMAMLANDI, CEVAP YOK. Gerçek konumu slave'in sonraki paketi yazar. Aynı sıra numarasıyla ikinci kez gelen komut yeniden uygulanmaz, yalnızca cevabı tekrar yollanır.

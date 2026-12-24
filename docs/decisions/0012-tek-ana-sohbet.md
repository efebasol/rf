# 0012 — Proje tek ana sohbetten yönetilir

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Neden:** Kararlar farklı sohbetlere dağılınca aynı şey tekrar anlatılıyordu. Her iş tek sohbette yapılınca da o sohbet şişiyor ve çok token yiyor.

**Karar:**
- Bir ana sohbet var. Kararlar orada verilir, büyük işler alt ajana dağıtılır, ana sohbete kısa sonuç döner.
- Verilen karar aynı gün bu klasöre yazılır. Ana sohbet ağırlaşınca yenisi açılır, bu klasörü okuyup kaldığı yerden devam eder.
- Kısa soru ve küçük düzeltme ana sohbette yapılır, onun için ajan çalıştırılmaz.

**Alternatifler:** Konu başına ayrı sohbet (eski düzen).

**Sonuç / bedeli:** Alt ajanlar da aynı limitten yer, toplam token azalmaz. Basit işler küçük modele verilerek dengelenir. Kurallar [`CLAUDE.md`](../../CLAUDE.md) dosyasında, ajanlar `.claude/agents/` klasöründe.

# 0009 — Kimlik doğrulama bitmeden gerçek vana bağlanmaz

**Tarih:** 24 Aralık 2026
**Durum:** kabul

**Neden:** Paket formatı açık. Aynı modülü alan biri "vanayı aç" paketini kendisi yollayabilir ya da havadan kaydettiği paketi sonra tekrar yollayabilir. Bunu şifreleme tek başına çözmez, paketin gerçekten gateway'den geldiğini gösteren imza (MIC) ve sayaç gerekir.

**Alternatifler:** Önce sahaya çıkıp sonra eklemek. İlk pilotta vana yerine yalnızca ölçüm yapılırsa olur.

**Sonuç / bedeli:** Faz 3'ün kimlik doğrulama kısmı vanadan önce biter. Her pakete 4 bayt eklenir. Slottaki en büyük paket 26 bayta ve 62 ms'ye çıkar, 70 ms'lik slota sığar. Şifreli yayının kuralları için satıştan önce BTK'ye yazılı sorulur.

---
issue: 25
---
A1 ölçüm sonuçları:

- USB pad sırası: **1 GND, 2 D+, 3 D−, 4 VBUS**. 2 numaralı pad PA12'ye (33. bacak), 3 numaralı pad PA11'e (32. bacak) gidiyor. Fotoğraftan çıkarılan sıra (1 VBUS … 4 GND) tersti, öyle kalsaydı VBUS ile GND ters bağlanıp modül yanacaktı.
- `STLINK_V2_Mini` sembolünde pad numaraları düzeltildi. Pin'lerin yeri ve adı aynı, sadece numaraları değişti: VBUS → 4, D+ → 2, D− → 3, GND_USB → 1. Şemada sembol kullanılıyorsa KiCad'de "Update Symbols from Library" ile güncellenmeli.
- 7-12, 8-13 ve 9-14 modülün içinde bağlı. #26'daki "telle bağla" maddesi kaldırıldı.
- MP pad'leri GND'ye bağlı değil, sadece mekanik tutturma.

Kalanlar: başka bir ST-Link ile test, VBUS-GND kısa devre kontrolü, CLK via'sı, 1:1 çıktı.

# rf — LoRa Telemetri / Telekomut Sistemi

Donanım, firmware ve yazılımın tek yerden yönetildiği repo.

## Klasör yapısı

```
rf/
├── docs/
│   ├── architecture/        sistem şemaları, protokol spec'i
│   ├── decisions/           tasarım kararları (neden X, neden Y)
│   └── templates/           errata vb. şablonlar
├── hardware/
│   ├── lib/                 ORTAK KiCad kütüphanesi (sembol, footprint, 3D)
│   ├── devboard/            protokol geliştirme kartı (2× Ra-01SH + STM32F103)
│   ├── node/                saha kartı (sensör / aktüatör)
│   └── gateway/             merkez kart
├── firmware/
│   ├── drivers/sx126x/      radyo sürücüsü (kart bağımsız)
│   ├── protocol/            LoRa protokolü (kart bağımsız)
│   ├── boards/              BSP: kart + rev başına pin tanımları
│   └── apps/                devboard_test / node / gateway
├── software/                PC yer istasyonu, adaptörler (sonra)
└── tools/                   scriptler
```

## Donanım revizyon akışı

1. KiCad kaynağı **tek kopya**: `hardware/<kart>/` içinde çalışılır, rev için klasör kopyalanmaz.
2. Üretime gönderirken çıktılar `hardware/<kart>/production/revX/` içine alınır:
   `gerber/`, `bom.csv`, `positions.csv`, `schematic.pdf`. Bu klasöre sonradan dokunulmaz.
3. Aynı gün git tag'i atılır: `<kart>-revX`.
4. Kart gelince test edilir, hatalar `production/revX/errata.md` dosyasına yazılır
   (şablon: `docs/templates/errata.md`).
5. Düzeltmeler yine aynı kaynak dosyada yapılır, başlık bloğu ve silkscreen bir sonraki rev'e çekilir.
6. Bir sonraki rev, önceki rev'in errata'sındaki her satır kapanmadan üretime gitmez.

Eski bir rev'i KiCad'de açmak için: `git checkout <kart>-revA` → bak → `git checkout main`.

## Tag kuralları

| Aile | Format | Örnek | Ne zaman |
|---|---|---|---|
| Donanım | `<kart>-rev<Harf>` | `devboard-revA`, `node-revB` | Gerber üreticiye gittiği gün |
| Firmware | `fw-<uygulama>-v<büyük>.<küçük>.<yama>` | `fw-node-v0.2.0` | Çalışan sürüm çıktığında |

- **Donanım harfi:** bakır değiştiyse yeni harf. Sadece BOM değeri değiştiyse yeni harf yok, errata'ya not.
- **Firmware sayısı:** yama = hata düzeltme, küçük = yeni özellik, büyük = eski cihazlarla haberleşmeyi bozan protokol değişikliği.
- Tag atıldıktan sonra **taşınmaz, silinmez.**
- Firmware açılışta kart ve sürümünü basar (ör. `node rev B, fw 0.3.0`).

```
git tag -a devboard-revA -m "devboard revA - üretime gönderildi"
git push origin devboard-revA
```

## KiCad kütüphanesi

Her kartın `sym-lib-table` / `fp-lib-table` dosyasında **göreli yol** kullanılır:

```
${KIPRJMOD}/../lib/rf.kicad_sym
${KIPRJMOD}/../lib/rf.pretty
```

Mutlak yol (`/Users/...`, `C:\...`) yazılmaz; yoksa Mac ↔ Windows arasında proje açılmaz.
Yeni parça önce `hardware/lib/` içine eklenir, kartlar oradan kullanır.

## Firmware kuralları

- `drivers/` ve `protocol/` hiçbir pin bilmez.
- Pin bilgisi yalnızca `boards/<kart>_rev<X>/` içinde.
- Yeni rev'de pin değişirse eski BSP kopyalanır, sadece farklar düzeltilir.
- CubeMX projeleri **CMake** olarak üretilir (Mac + Windows aynı derleme).

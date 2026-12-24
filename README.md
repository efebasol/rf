# rf: LoRa Telemetri ve Telekomut Sistemi

868 MHz LoRa üzerinden çalışan, sahadaki kartlardan veri toplayan ve onlara komut gönderen bir sistem. Donanım (KiCad), firmware (STM32) ve ileride PC tarafındaki yazılım bu tek repoda tutuluyor.

> **Not:** Bu projenin şemaları, PCB tasarımları ve kodu Efe Başol'a aittir. Kararları Efe verir, çizimi ve kodlamayı Efe yapar. Claude (Anthropic) projede mentör olarak kullanılıyor: Efe takıldığı yerde soru sorar, Claude yöntemi ve gerekçesini anlatır. Repo düzeni, dokümantasyon ve issue takibi Claude'un yardımıyla tutuluyor.

## Gereksinimler

| Araç | Sürüm | Not |
|---|---|---|
| KiCad | **10.x** | Herkes aynı ana sürümü kullanmalı. Yeni sürümde kaydedilen dosya eski sürümde açılmaz. |
| Python | 3.10+ | `tools/` scriptleri için. Ek paket gerekmez. |
| Git LFS | güncel | 3D modeller için. Mac: `brew install git-lfs && git lfs install`. Windows'ta Git ile birlikte gelir. |
| STM32CubeMX / CubeIDE | güncel | Projeler CMake olarak üretilir. |

## Proje ne yapacak?

Sistem iki tür karttan oluşur:

- **node:** Sahaya konan kart. Ya veri gönderir (sıcaklık, su seviyesi gibi) ya da komut alır (valf açma, bant durdurma gibi). Pille ya da hat beslemesiyle çalışabilir.
- **gateway:** Node'larla LoRa üzerinden konuşan merkez kart. Topladığı veriyi bilgisayara, PLC'ye (Modbus) ya da MQTT'ye aktarır.

Bunlardan önce protokolü geliştirmek için bir **devboard** tasarlanıyor: bir STM32F103 ve iki Ai-Thinker Ra-01SH (SX1262) modülü aynı kartta. İki radyo birbiriyle konuşarak protokol masada test edilir.

### Yol haritası

| Faz | İş | Ne zaman bitmiş sayılır |
|---|---|---|
| 0 | Protokol bilgisayarda, sahte radyoyla (milestone M0) | %20 kayıpta 1000 komutun hiçbiri iki kez uygulanmıyor, 10 node ile 1 saatlik simülasyonda sıfır çakışma |
| 1 | Temel noktadan noktaya (P2P) protokol, devboard'da RF1 ile RF2 arasında | 1000 paketin %99'u ACK ile ulaşıyor, süreler ölçülmüş |
| 2 | Telemetri/telekomut sistemi: beacon, TDMA slotları, Kanal U / Kanal D, CAD ile dinleyip gönderme, ACK | S1–S4 dört slave, bilgisayardaki Modbus master'dan okunuyor ve komut alıyor |
| 3 | Şifreleme, önce kimlik doğrulama | Sahte ve tekrar yollanan komutlar reddediliyor, ek süre ölçülmüş. Gerçek vana bundan önce bağlanmaz. |
| 4 | Karıştırmaya karşı frekans atlama (FHSS) | Bir kanal bozulunca sistem kesintisiz devam ediyor |

Donanım aynı anda M1–M5 milestone'larıyla yürüyor. İkisi de [sistem şemasında](docs/architecture/README.md), kararların nedeni [karar defterinde](docs/decisions/README.md).

Acil durdurma LoRa'ya bırakılmaz, kablolu güvenlik hattı üzerinden yapılır. LoRa üzerinden gönderilen durdurma komutu normal çalışma durdurmasıdır.

## Durum

| Parça | Durum |
|---|---|
| devboard | revB çiziliyor (M1). revA iptal edildi, `devboard-revA` tag'inde duruyor. |
| node | Başlanmadı |
| gateway | Başlanmadı |
| firmware | Sırada M0: protokol bilgisayarda, kart beklenmeden |
| PC yazılımı | Başlanmadı |

## Klasörler ve dosyalar

```
rf/
├── docs/
├── hardware/
│   ├── lib/
│   ├── devboard/
│   ├── node/
│   └── gateway/
├── firmware/
│   ├── drivers/
│   ├── protocol/
│   ├── boards/
│   └── apps/
├── software/
├── tools/
└── .github/
```

### Kök dizin

| Dosya | Ne işe yarar |
|---|---|
| `README.md` | Şu an okuduğun dosya. Projeye giriş ve kurallar. |
| `LICENSE.md` | Hangi klasörün hangi lisansla dağıtıldığını anlatır. |
| `LICENSES/` | Lisansların tam metinleri. |
| `.gitignore` | Git'e girmemesi gereken dosyalar: KiCad yedekleri ve önbellekleri, derleme çıktıları, `.DS_Store`. |
| `.githooks/pre-commit` | Her commit'te 3D yollarını düzeltir, kart klasöründe kütüphane kalmışsa commit'i durdurur. |
| `.gitattributes` | KiCad dosyalarını her işletim sisteminde LF satır sonuyla tutar, Mac ve Windows arasında gereksiz fark çıkmasını önler. 3D modelleri Git LFS'e yönlendirir. |

### `docs/`: Dokümantasyon

| Yol | Ne işe yarar |
|---|---|
| `docs/architecture/` | Sistem şeması: yazılım ve donanım tek çizimde. Hangi bilginin asıl yerinin neresi olduğu da burada yazar. |
| `docs/decisions/` | Karar defteri. Verilen ve açık bütün kararlar klasördeki `README.md`'de listeli, her kararın nedeni ayrı bir dosyada. |
| `docs/gereksinimler.md` | Sistemin tutması gereken sayılar: node sayısı, gecikme, güvenli durum süresi, yayın sınırları. |
| `docs/templates/errata.md` | Errata şablonu. Üretilen bir kartta bulunan hatalar bu biçimde yazılır. |

### `hardware/`: Donanım (KiCad)

| Yol | Ne işe yarar |
|---|---|
| `hardware/lib/rf_symbols.kicad_sym` | Elle çizilen semboller. KiCad'deki adı `rf_symbols`. |
| `hardware/lib/rf_footprints.pretty/` | Elle çizilen footprint'ler. KiCad'deki adı `rf_footprints`. |
| `hardware/lib/3dmodels/` | Elle eklenen 3D modeller (STEP). Git LFS'te tutulur. |
| `hardware/lib/rf_jlc.kicad_sym` | JLCImport ile indirilen semboller. KiCad'deki adı `rf_jlc`. |
| `hardware/lib/rf_jlc.pretty/` | JLCImport ile indirilen footprint'ler. |
| `hardware/lib/rf_jlc.3dshapes/` | JLCImport ile indirilen 3D modeller (`.wrl` ve `.step`). Git LFS'te tutulur. |
| `hardware/lib/sym-lib-table.template` | Yeni kart açarken kart klasörüne `sym-lib-table` adıyla kopyalanır. |
| `hardware/lib/fp-lib-table.template` | Yeni kart açarken kart klasörüne `fp-lib-table` adıyla kopyalanır. |
| `hardware/devboard/` | Protokol geliştirme kartının KiCad projesi. |
| `hardware/devboard/docs/revb-devboard-listesi.md` | Devboard revB'nin bütün kararları, pinleri, parça değerleri ve çalıştırma sırası. Şemada bir pin değişirse önce 3. bölüm düzeltilir. Şema bitince pinler `pinmap.md` dosyasına taşınacak (#17). |
| `hardware/devboard/docs/revb-devboard-semalar.pdf` | USB köşesinin yerleşimi ve pin pin bağlantıları. |
| `hardware/devboard/production/` | Üretime gönderilen her revizyonun çıktıları (`revA/`, `revB/`…). |
| `hardware/node/` | Saha kartı (henüz boş). |
| `hardware/gateway/` | Merkez kart (henüz boş). |

Her kartın `production/revX/` klasöründe şunlar bulunur:

| Dosya | İçerik |
|---|---|
| `gerber/` | Üreticiye gönderilen gerber ve delik dosyaları |
| `bom.csv` | Malzeme listesi |
| `positions.csv` | Dizgi için parça konumları |
| `schematic.pdf` | O revizyonun şeması |
| `errata.md` | Kart geldikten sonra bulunan hatalar |

### `firmware/`: STM32 yazılımı

| Yol | Ne işe yarar |
|---|---|
| `firmware/drivers/sx126x/` | SX1262 radyo sürücüsü. Hangi karta takıldığını bilmez. |
| `firmware/protocol/` | LoRa protokolü: paket yapısı, zamanlama, ACK, şifreleme. Kart bağımsız. |
| `firmware/boards/` | Her kartın ve revizyonun pin tanımları ve başlangıç ayarları (ör. `devboard_revA/`). |
| `firmware/apps/` | Çalıştırılan uygulamalar: `devboard_test`, `node`, `gateway`. |

### Diğerleri

| Yol | Ne işe yarar |
|---|---|
| `software/` | PC tarafı: yer istasyonu, Modbus ve MQTT adaptörleri. Sonra başlanacak. |

### `tools/`: Yardımcı scriptler

| Dosya | Ne işe yarar |
|---|---|
| `tools/fix_3d_paths.py` | JLCImport'un yazdığı mutlak 3D model yollarını göreli yola çevirir. Commit sırasında kendiliğinden çalışır. |
| `tools/lib_import.py` | Kart klasörüne yanlışlıkla inen ya da başka bir kütüphanedeki parçaları `rf_jlc`'ye taşır. Normalde gerekmez. |
| `tools/kicad_check.py` | Bütün kartlarda ERC, DRC ve mutlak yol kontrolü yapar. GitHub Actions da bunu çalıştırır. |
| `tools/kicad_diff.py` | İki sürüm arasındaki şema ve PCB farkını tarayıcıda açılan bir sayfa olarak gösterir. |
| `tools/export_production.py` | Gerber, delik, BOM, pozisyon ve şema PDF'ini `production/revX/` altına üretir. |
| `tools/kicad_common.py` | Diğer scriptlerin ortak kodu: kicad-cli'yi bulma, kartları listeleme. |

### Claude ile çalışma

| Yol | Ne işe yarar |
|---|---|
| `CLAUDE.md` | Claude'un bu repoda uyacağı kurallar. Yeni sohbet önce bunu okur. |
| `.claude/agents/` | Ana sohbetin iş verdiği alt ajanlar: donanım denetçisi, protokol denetçisi, araştırmacı, issue yazarı. |

### `.github/`: GitHub ayarları

| Yol | Ne işe yarar |
|---|---|
| `.github/workflows/kicad-check.yml` | Her push'ta ERC/DRC kontrolü. |
| `.github/workflows/kicad-diff.yml` | Donanımı değiştiren her push'ta görsel fark üretir. |
| `.github/workflows/release.yml` | `<kart>-revX` tag'i gelince üretim çıktılarını GitHub Release'e ekler. |
| `.github/workflows/labels.yml` | `labels.yml` değişince GitHub'daki etiketleri günceller. |
| `.github/workflows/issue-labeler.yml` | Issue formunda seçilen kart, revizyon ve önceliğe göre etiket ekler. |
| `.github/workflows/create-issues.yml` | `.github/issues/` altındaki dosyaları efebasol-ai[bot] adına issue olarak açar ve efebasol'a atar. |
| `.github/issues/` | Açılacak issue'lar, her biri bir markdown dosyası. Başlık bloğundaki `milestone` satırı issue'yu o milestone'a koyar, `milestone_desc` milestone'un açıklamasını belirler. Aynı başlıkta issue varsa tekrar açılmaz. |
| `.github/labels.yml` | Bütün etiketlerin listesi. Etiket eklemek ya da değiştirmek için bu dosya düzenlenir. |
| `.github/issue-labeler.yml` | Formdaki seçimleri etiketlere eşleyen kurallar. |
| `.github/ISSUE_TEMPLATE/` | Issue formları: donanım hatası, firmware hatası, özellik, görev, tasarım kararı, soru. |

## Çalışma düzeni

- Her bilginin bir asıl yeri var ([liste](docs/architecture/README.md#hangi-bilginin-asıl-yeri-neresi)). Issue'lar değeri tekrar yazmaz, oraya bağlantı verir.
- Her iş kısa bir dalda yapılır ve PR ile `main`'e girer. Kontroller kırmızıysa birleştirilmez, tag atılmaz.
- Çizimi ya da kodu çizenden başkası kontrol eder: arkadaş ya da denetçi ajan.
- Layout'a geçmeden parçalar kilitlenir: her satırda kod, kılıf, satıcı ve stok.
- Bir milestone, kapı issue'su kapanmadan bitmiş sayılmaz. Kapatırken ölçüm sonucu ya da test çıktısı eklenir.
- Karar verilince aynı gün [karar defterine](docs/decisions/README.md) yazılır.

## Donanım revizyonları

KiCad kaynağı her kart için tek kopyadır. Yeni revizyon için klasör kopyalanmaz.

1. Çizim her zaman `hardware/<kart>/` içinde yapılır.
2. Kart üretime gönderilirken çıktılar üretilir: `python3 tools/export_production.py devboard A`. Çıktılar `production/revA/` içine yazılır, bu klasöre sonradan dokunulmaz.
3. Aynı gün `<kart>-revX` tag'i atılır ve push edilir. GitHub Actions ERC/DRC'yi tekrar çalıştırır, temizse çıktıları Release olarak yayınlar.
4. Kart gelince test edilir, bulunan hatalar `production/revX/errata.md` dosyasına yazılır.
5. Düzeltmeler yine aynı KiCad dosyalarında yapılır. Başlık bloğu ve silkscreen bir sonraki revizyona çekilir.
6. Errata'daki bütün satırlar kapanmadan sonraki revizyon üretime gitmez.

Eski bir revizyonu KiCad'de açmak için:

```
git checkout devboard-revA   # eski hâli aç, incele
git checkout main            # geri dön
```

## Tag kuralları

| Tür | Biçim | Örnek | Ne zaman atılır |
|---|---|---|---|
| Donanım | `<kart>-rev<Harf>` | `devboard-revA`, `node-revB` | Gerber üreticiye gittiği gün |
| Firmware | `fw-<uygulama>-v<büyük>.<küçük>.<yama>` | `fw-node-v0.2.0` | Çalışan bir sürüm çıktığında |

- **Donanım harfi:** Bakırda değişiklik varsa yeni harf açılır. Sadece BOM'daki bir değer değiştiyse yeni harf açılmaz, errata'ya not düşülür.
- **Firmware sürümü:** Yama hata düzeltmesidir. Küçük sayı yeni özellik demektir. Büyük sayı, eski cihazlarla haberleşmeyi bozan bir protokol değişikliğinde artar.
- Atılan tag taşınmaz ve silinmez.
- Firmware açılışta kartı ve sürümünü seri porta yazar (ör. `node rev B, fw 0.3.0`).

```
git tag -a devboard-revA -m "devboard revA üretime gönderildi"
git push origin devboard-revA
```

## KiCad kütüphanesi

Kartlar ortak kütüphaneyi göreli yolla kullanır. Yeni bir kart açarken `hardware/lib/` içindeki iki şablonu kart klasörüne kopyala:

```
cp hardware/lib/sym-lib-table.template hardware/<kart>/sym-lib-table
cp hardware/lib/fp-lib-table.template  hardware/<kart>/fp-lib-table
```

Şablonlardaki yollar şunlar:

```
${KIPRJMOD}/../lib/rf_symbols.kicad_sym
${KIPRJMOD}/../lib/rf_footprints.pretty
${KIPRJMOD}/../lib/rf_jlc.kicad_sym
${KIPRJMOD}/../lib/rf_jlc.pretty
${KIPRJMOD}/../lib/3dmodels/<model>.step          ← elle eklenen footprint'lerde 3D yolu
${KIPRJMOD}/../lib/rf_jlc.3dshapes/<model>.wrl    ← JLCImport footprint'lerinde 3D yolu
```

`/Users/...` ya da `C:\...` gibi mutlak yollar yazılmaz, yazılırsa proje başka bir bilgisayarda açılmaz. `kicad_check.py` mutlak yol bulursa hata verir.

### JLCImport ayarı (her bilgisayarda bir kez)

JLCImport parçaları doğrudan ortak lib'e, `rf_jlc` adıyla indirecek şekilde ayarlanır:

1. PCB editöründe JLCImport'u aç.
2. Hedef (destination) olarak **Global**'i seç.
3. Klasör olarak repodaki `hardware/lib` klasörünü göster (ör. `~/Desktop/rf/hardware/lib`).
4. Kütüphane adına (Library) **`rf_jlc`** yaz.

Bundan sonra indirilen her parça `rf_jlc.kicad_sym`, `rf_jlc.pretty/` ve `rf_jlc.3dshapes/` içine düşer, ayrıca bir şey yapılmaz.

JLCImport, varsayılan klasör dışına indirdiğinde 3D model yolunu mutlak yazar (`/Users/.../rf_jlc.3dshapes/X.wrl`). Bu yol başka bilgisayarda yoktur. Commit sırasında çalışan hook bu yolları `${KIPRJMOD}/../lib/rf_jlc.3dshapes/X.wrl` hâline getirir. Elle çalıştırmak için: `python3 tools/fix_3d_paths.py`.

### Git hook'u (her bilgisayarda bir kez)

Repoyu klonladıktan sonra:

```
git config core.hooksPath .githooks
```

Hook her commit'te iki şey yapar: 3D yollarını düzeltir ve kart klasöründe kütüphane kalmışsa commit'i durdurur.

### Diğer durumlar

JLCImport yanlışlıkla **Project** modunda kalırsa parçalar kartın klasörüne düşer (`hardware/devboard/JLCImport.*`) ve hook commit'i durdurur. KiCad'i kapatıp şunu çalıştır:

```
python3 tools/lib_import.py
```

Parçalar `rf_jlc`'ye taşınır, şema ve PCB'deki referanslar düzeltilir, kart klasörü temizlenir.

PCM'den kurulan JLCPCB kütüphanesi gibi başka bir kütüphaneden parça kopyalamak için:

```
python3 tools/lib_import.py --from ~/Documents/KiCad/10.0/3rdparty STM32F103C8T6
```

## Firmware kuralları

- `drivers/` ve `protocol/` hiçbir pin bilmez. Pin bilgisi yalnızca `boards/` içinde durur.
- Yeni bir revizyonda pin değişirse eski kartın klasörü kopyalanır (ör. `devboard_revA` → `devboard_revB`), yalnızca değişen pinler düzeltilir.
- CubeMX projeleri CMake olarak üretilir. Böylece Mac ve Windows'ta aynı şekilde derlenir.

## Kontrol ve fark araçları

### Yerelde

```
python3 tools/kicad_check.py                     # bütün kartlarda ERC + DRC + yol kontrolü
python3 tools/kicad_check.py devboard --warnings # tek kart, uyarılar da hata sayılır

python3 tools/kicad_diff.py --open               # son commit ↔ kaydedilmemiş değişiklikler
python3 tools/kicad_diff.py devboard-revA main --open
```

`kicad_diff.py` her şema sayfası ve PCB katmanı için üç görünüm üretir: eski, yeni ve fark. Farkta kırmızı silineni, yeşil ekleneni gösterir. Değişmeyen sayfalar listede gri kalır. Scriptler kicad-cli'yi kendisi bulur (Mac'te `/Applications/KiCad`, Windows'ta `Program Files/KiCad`). Başka bir yerdeyse `KICAD_CLI` ortam değişkeniyle yolu verilir.

### GitHub Actions

| Ne zaman | Ne olur |
|---|---|
| `hardware/` değişen her push ve PR | ERC/DRC çalışır. Hata varsa commit'in yanında kırmızı çarpı çıkar, raporlar artifact olarak indirilir. |
| `hardware/` değişen her push ve PR | Önceki commit ile görsel fark üretilir. Actions → ilgili çalışma → `kicad-fark` artifact'ı → `index.html`. |
| `<kart>-revX` tag'i | ERC/DRC temizse gerber, BOM, pozisyon ve şema PDF'i Release'e eklenir. |
| Elle (Actions → KiCad görsel fark → Run workflow) | İstediğin iki sürümü karşılaştırır, ör. `devboard-revA` ↔ `main`. |

Workflow'lar `kicad/kicad:10.0` Docker imajını kullanır. Başka bir sürüm gerekirse Settings → Secrets and variables → Actions → Variables altında `KICAD_IMAGE` değişkeni tanımlanır.

## Issue'lar ve etiketler

Boş issue açılamaz, altı formdan biri seçilir: donanım hatası, firmware hatası, özellik, görev, tasarım kararı, soru. Formda seçilen kart, revizyon, alan ve öncelik otomatik olarak etikete dönüşür.

Etiketler gruplara ayrılır: `tür:`, `alan:`, `kart:`, `rev:`, `öncelik:`, `durum:`. Tam liste `.github/labels.yml` dosyasında. Etiket eklemek ya da değiştirmek için bu dosya düzenlenip push edilir. GitHub'daki etiketler dosyaya göre güncellenir, dosyada olmayan etiketler silinir.

Üretilmiş kartta bulunan hata `tür: errata` etiketini alır. Bir sonraki revizyonda düzeltilecekse `durum: sonraki rev` eklenir. Revizyon çıkmadan önce bu etiketli açık issue kalmamalıdır.

## Git LFS

3D modeller (`.step`, `.stp`, `.wrl`) birkaç MB tutar ve her değişiklikte repoyu büyütür. Bu yüzden Git LFS'te tutulur. Kural `.gitattributes` dosyasında tanımlı. Tek yapılması gereken her bilgisayarda bir kez LFS'i kurmak:

```
brew install git-lfs     # Mac
git lfs install          # Mac ve Windows
```

LFS kurulmadan 3D model commit'lenirse dosya normal git'e girer. Emin olmak için: `git lfs ls-files`. GitHub'ın ücretsiz LFS kotası aylık 1 GB indirme olduğu için workflow'lar LFS dosyalarını indirmez.

## Katkıda bulunanlar

| | Rol |
|---|---|
| [Efe Başol](https://github.com/efebasol) | Donanım, firmware, proje sahibi |

<!-- Arkadaşının GitHub kullanıcı adı gelince buraya eklenecek. -->

## Lisans

| Klasör | Lisans |
|---|---|
| `hardware/`, `docs/` | [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt) |
| `firmware/`, `software/`, `tools/` | [MIT](LICENSES/MIT.txt) |

Ayrıntılar [LICENSE.md](LICENSE.md) dosyasında.

# rf: LoRa Telemetri ve Telekomut Sistemi

868 MHz LoRa üzerinden çalışan, sahadaki kartlardan veri toplayan ve onlara komut gönderen bir sistem. Donanım (KiCad), firmware (STM32) ve ileride PC tarafındaki yazılım bu tek repoda tutuluyor.

> **Not:** Bu projenin şemaları, PCB tasarımları ve kodu Efe Başol'a aittir. Kararları Efe verir, çizimi ve kodlamayı Efe yapar. Claude (Anthropic) projede mentör olarak kullanılıyor: Efe takıldığı yerde soru sorar, Claude yöntemi ve gerekçesini anlatır. Repo düzeni, dokümantasyon ve issue takibi Claude'un yardımıyla tutuluyor.

## Proje ne yapacak?

Sistem iki tür karttan oluşur:

- **node:** Sahaya konan kart. Ya veri gönderir (sıcaklık, su seviyesi gibi) ya da komut alır (valf açma, bant durdurma gibi). Pille ya da hat beslemesiyle çalışabilir.
- **gateway:** Node'larla LoRa üzerinden konuşan merkez kart. Topladığı veriyi bilgisayara, PLC'ye (Modbus) ya da MQTT'ye aktarır.

Bunlardan önce protokolü geliştirmek için bir **devboard** tasarlanıyor: bir STM32F103 ve iki Ai-Thinker Ra-01SH (SX1262) modülü aynı kartta. İki radyo birbiriyle konuşarak protokol masada test edilir.

### Yol haritası

1. Temel noktadan noktaya (P2P) protokol
2. Telemetri/telekomut sistemi: beacon + TDMA, uplink/downlink kanalları, CAD ile dinleyip gönderme, ACK
3. Şifreleme
4. Karıştırmaya karşı frekans atlama (FHSS)

Acil durdurma LoRa'ya bırakılmaz, kablolu güvenlik hattı üzerinden yapılır. LoRa üzerinden gönderilen durdurma komutu normal çalışma durdurmasıdır.

## Durum

| Parça | Durum |
|---|---|
| devboard | Şema çiziliyor (revA) |
| node | Başlanmadı |
| gateway | Başlanmadı |
| firmware | Başlanmadı |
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
└── tools/
```

### Kök dizin

| Dosya | Ne işe yarar |
|---|---|
| `README.md` | Şu an okuduğun dosya. Projeye giriş ve kurallar. |
| `LICENSE.md` | Hangi klasörün hangi lisansla dağıtıldığını anlatır. |
| `LICENSES/` | Lisansların tam metinleri. |
| `.gitignore` | Git'e girmemesi gereken dosyalar: KiCad yedekleri ve önbellekleri, derleme çıktıları, `.DS_Store`. |
| `.gitattributes` | KiCad dosyalarını her işletim sisteminde LF satır sonuyla tutar. Mac ve Windows arasında gereksiz fark çıkmasını önler. |

### `docs/`: Dokümantasyon

| Yol | Ne işe yarar |
|---|---|
| `docs/architecture/` | Sistem şemaları ve protokol tanımı. Kartların birbiriyle nasıl konuştuğu burada anlatılır. |
| `docs/decisions/` | Tasarım kararları. "Neden SX1262, neden 868 MHz" gibi soruların cevabı her karar için ayrı bir dosyada tutulur. Biçimi klasördeki `README.md` dosyasında. |
| `docs/templates/errata.md` | Errata şablonu. Üretilen bir kartta bulunan hatalar bu biçimde yazılır. |

### `hardware/`: Donanım (KiCad)

| Yol | Ne işe yarar |
|---|---|
| `hardware/lib/rf.kicad_sym` | Bütün kartların ortak sembol kütüphanesi. |
| `hardware/lib/rf.pretty/` | Ortak footprint kütüphanesi. |
| `hardware/lib/3dmodels/` | Footprint'lerin 3D modelleri (STEP). |
| `hardware/devboard/` | Protokol geliştirme kartının KiCad projesi. |
| `hardware/devboard/docs/pinmap.md` | Devboard'un pin haritası, güç yapısı ve firmware'e geçerken dikkat edilecekler. Şemada bir pin değişirse önce bu dosya düzeltilir. |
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
| `tools/` | Yardımcı scriptler: BOM çıkarma, firmware yükleme vb. |

## Donanım revizyonları

KiCad kaynağı her kart için tek kopyadır. Yeni revizyon için klasör kopyalanmaz.

1. Çizim her zaman `hardware/<kart>/` içinde yapılır.
2. Kart üretime gönderilirken çıktılar `production/revX/` içine alınır. Bu klasöre sonradan dokunulmaz.
3. Aynı gün `<kart>-revX` tag'i atılır.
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

Kartlar ortak kütüphaneyi göreli yolla kullanır. Her kartın `sym-lib-table` ve `fp-lib-table` dosyasında şu yollar bulunur:

```
${KIPRJMOD}/../lib/rf.kicad_sym
${KIPRJMOD}/../lib/rf.pretty
```

`/Users/...` ya da `C:\...` gibi mutlak yollar yazılmaz, yazılırsa proje başka bir bilgisayarda açılmaz. Yeni bir parça önce `hardware/lib/` içine eklenir, kartlar onu oradan kullanır.

## Firmware kuralları

- `drivers/` ve `protocol/` hiçbir pin bilmez. Pin bilgisi yalnızca `boards/` içinde durur.
- Yeni bir revizyonda pin değişirse eski kartın klasörü kopyalanır (ör. `devboard_revA` → `devboard_revB`), yalnızca değişen pinler düzeltilir.
- CubeMX projeleri CMake olarak üretilir. Böylece Mac ve Windows'ta aynı şekilde derlenir.

## Lisans

| Klasör | Lisans |
|---|---|
| `hardware/`, `docs/` | [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt) |
| `firmware/`, `software/`, `tools/` | [MIT](LICENSES/MIT.txt) |

Ayrıntılar [LICENSE.md](LICENSE.md) dosyasında.

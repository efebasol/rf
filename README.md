# RF · LoRa Telemetri ve Telekomut Sistemi

RF, sahadaki sensörlerden veri toplamak ve cihazlara komut göndermek için geliştirilen bir **868 MHz LoRa haberleşme protokolü ve donanım projesidir**. İlk hedef, tek bir geliştirme kartında iki radyo arasında paket gönderimini, alındı onayını (ACK) ve bağlantı koptuğunda yeniden denemeyi doğrulamak.

[Devboard çizimi](hardware/devboard/docs/devboard.excalidraw) · [Pin tablosu](hardware/devboard/docs/pinmap.md) · [Sistem mimarisi](docs/architecture.excalidraw) · [Yol haritası](https://github.com/efebasol/rf/milestones)

## İlk prototip · Devboard revB

Kart tasarım aşamasında. Tek bir **STM32F103C8T6**, ayrı SPI hatlarına bağlı iki **Ra-01SH (SX1262)** modülünü yönetiyor. RF1 merkez (gateway), RF2 saha cihazı (node) rolünü üstleniyor. İki rol arasındaki paketler radyo üzerinden iletiliyor.

```mermaid
flowchart TB
    PC["Bilgisayar"] -->|USB-C| HUB["FE1.1S"]
    HUB --> LOG["CH340G"]
    HUB --> DBG["ST-Link V2"]
    LOG <-->|USART1| MCU["STM32F103C8T6"]
    DBG -->|SWD| MCU
    MCU <-->|SPI1| R1["RF1 · Gateway"]
    MCU <-->|SPI2| R2["RF2 · Node"]
    R1 <-->|LoRa 868 MHz| R2
```

Bu düzenekle paket kaybı, cevap süresi ve yeniden deneme davranışı masada ölçülebilir. Menzil ve bağımsız saatlerle çalışma testleri için ikinci bir kart gerekir.

## Hedef sistem

Bir saha cihazı örneğin depodaki su seviyesini ölçüp gateway’e iletir. Gateway bu veriyi bir PLC’ye veya bilgisayara aktarır. Komutlar aynı yolu ters yönde izler.

```mermaid
flowchart LR
    S["Sensör veya aktüatör"] <--> N["Node"]
    N <-->|LoRa| G["Gateway"]
    G <-->|Modbus veya MQTT| P["PLC veya bilgisayar"]
```

Saha kartları, Modbus ve MQTT sonraki aşamalar için planlanıyor. Acil durdurma kablolu güvenlik hattında kalır. Kimlik doğrulama tamamlanmadan gerçek vana bağlanmaz.

## Geliştirme planı

Aktif kapsam devboard revB ve iki radyo arasındaki temel P2P haberleşme. İlk etapta tek kart monte edilecek.

| Aşama | Beklenen çıktı |
|---|---|
| M1 — Hardware Design | Şematik, pinmap, PCB ve üretim dosyaları |
| M2 — Hardware Bring-up | Tek kartta güç, USB, MCU, debug ve iki radyonun doğrulanması |
| M3 — P2P Communication | RF1 ile RF2 arasında ölçülmüş, ACK ve retry destekli haberleşme |

[Sıradaki görev](https://github.com/efebasol/rf/issues?q=is%3Aissue+is%3Aopen+label%3Anext) · [Açık işler](https://github.com/efebasol/rf/issues) · [Milestone’lar](https://github.com/efebasol/rf/milestones)

revA üretime girmeden iptal edildi. Eski dosyalar `devboard-revA` tag’inde.

## Proje dosyaları

Çizimleri görüntülemek için ilgili `.excalidraw` dosyasını indirip [Excalidraw](https://excalidraw.com/) editörüne sürükle.

| Yol | İçerik |
|---|---|
| [`hardware/`](hardware/README.md) | KiCad projeleri ve ortak kütüphane. `devboard/` üzerinde çalışılıyor, `node/` ve `gateway/` sonraki kartlar için ayrıldı. |
| `docs/` | Sistem mimarisi çizimi |
| [`tools/`](tools/README.md) | Kontrol, fark ve üretim çıktısı scriptleri |
| `.github/` | Workflow'lar, issue formları ve issue botu |

Firmware dizini ilk gerçek kodla birlikte açılacak.

## Gereksinimler

| Araç | Sürüm | Not |
|---|---|---|
| KiCad | **10.x** | Yeni sürümde kaydedilen dosya eski sürümde açılmaz. |
| Python | 3.10+ | `tools/` scriptleri için. Ek paket gerekmez. |
| Git LFS | güncel | 3D modeller için |
| STM32CubeMX, CubeIDE | güncel | Firmware aşamasında. Projeler CMake olarak üretilir. |

## Hızlı kurulum

```
git lfs install
git clone https://github.com/efebasol/rf.git
cd rf
git config core.hooksPath .githooks
```

Mac'te Git LFS önce `brew install git-lfs` ile kurulur, Windows'ta Git ile birlikte gelir. Sonra `hardware/devboard/devboard.kicad_pro` dosyasını KiCad'de aç. Parça indireceksen önce [JLCImport ayarını](hardware/README.md) yap.

Çalışma kuralları [CONTRIBUTING.md](CONTRIBUTING.md) dosyasında.

## Lisans

| Klasör | Lisans |
|---|---|
| `hardware/`, `docs/` | [CERN-OHL-W-2.0](LICENSES/CERN-OHL-W-2.0.txt) |
| `tools/`, ileride `firmware/` ve `software/` | [MIT](LICENSES/MIT.txt) |

Ayrıntılar [LICENSE.md](LICENSE.md) dosyasında.

## Geliştirici

[Efe Başol](https://github.com/efebasol)

Bu projenin donanım ve yazılım geliştirme çalışmaları Efe Başol tarafından yürütülmektedir. Yapay zekâ araçlarından teknik danışmanlık, dokümantasyon ve proje yönetimi süreçlerinde destek alınmaktadır.

# rf: LoRa Telemetri ve Telekomut Sistemi

868 MHz LoRa üzerinde çalışan, farklı saha uygulamalarına uyarlanabilen özgün bir haberleşme protokolü ve onun donanımı. İlk uygulama endüstriyel telemetri ve telekomut: sahadaki kartlardan veri toplamak ve onlara komut göndermek.

## Mimari

```mermaid
flowchart LR
    N["Node<br/>sensör, vana, motor"] <-->|"LoRa 868 MHz"| G["Gateway<br/>iki radyo"]
    G <-->|"Modbus, MQTT"| P["PC / PLC"]
```

- **Node:** Sahaya konan kart. Sıcaklık ya da su seviyesi gibi verileri iletir veya komut alır.
- **Gateway:** Node'larla LoRa üzerinden konuşan merkez. Veriyi PC'ye ve PLC'ye aktarır.
- **Devboard:** Protokolü masada geliştirmek için kullanılan kart. Üstünde bir STM32F103 ve iki Ai-Thinker Ra-01SH (SX1262) var, iki radyo birbiriyle konuşur.

Node, gateway, Modbus ve MQTT uzun vadeli hedeflerdir. Acil durdurma LoRa'ya bırakılmaz, kablolu güvenlik hattında kalır. Kimlik doğrulama tamamlanmadan gerçek vana bağlanmaz.

Bütün sistemin çizimi: [docs/architecture.excalidraw](docs/architecture.excalidraw). Dosyayı indirip [excalidraw.com](https://excalidraw.com) sayfasına sürükleyerek açabilirsin. Çizim mimariyi anlatır, güncel iş sırası GitHub'dadır.

## Durum

Aktif kapsam devboard revB ve iki radyo arasındaki temel P2P haberleşme. İlk etapta tek kart monte edilecek.

| Aşama | Beklenen çıktı |
|---|---|
| M1 — Hardware Design | Şematik, pinmap, PCB ve üretim dosyaları |
| M2 — Hardware Bring-up | Tek kartta güç, USB, MCU, debug ve iki radyonun doğrulanması |
| M3 — P2P Communication | RF1 ile RF2 arasında ölçülmüş, ACK ve retry destekli haberleşme |

[Sıradaki görev](https://github.com/efebasol/rf/issues?q=is%3Aissue+is%3Aopen+label%3Anext) · [Açık işler](https://github.com/efebasol/rf/issues) · [Milestone’lar](https://github.com/efebasol/rf/milestones)

revA üretime girmeden iptal edildi. Eski dosyalar `devboard-revA` tag’inde.

## Klasörler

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

Mac'te Git LFS önce `brew install git-lfs` ile kurulur, Windows'ta Git ile birlikte gelir. Sonra `hardware/devboard/devboard.kicad_pro` dosyasını KiCad'de aç. Parça indireceksen önce [JLCImport ayarını](hardware/README.md#jlcimport-ayarı-her-bilgisayarda-bir-kez) yap.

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

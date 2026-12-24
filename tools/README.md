| Repo kökünde · Python 3.10+ | Komut |
|---|---|
| B4/B5 → [pinler](../hardware/devboard/docs/pinmap.md) | `python3 tools/pinmap.py` |
| Pin eşleşmesi | `python3 tools/pinmap.py --check` |
| ERC / DRC ve yollar | `python3 tools/kicad_check.py` |
| Uyarı ve istisnaları hata say | `python3 tools/kicad_check.py devboard --warnings` |
| Üretim kontrolü | `python3 tools/kicad_check.py devboard --production` |
| Yerel fark | `python3 tools/kicad_diff.py --open` |
| İki sürüm | `python3 tools/kicad_diff.py devboard-revA main --open` |
| [Üretim çıktıları](../hardware/README.md) | `python3 tools/export_production.py devboard B` |
| 3D yolları · pre-commit | `python3 tools/fix_3d_paths.py` |
| JLCImport Project hatası · KiCad kapalı | `python3 tools/lib_import.py` |
| Harici kütüphane | `python3 tools/lib_import.py --from ~/Documents/KiCad/10.0/3rdparty STM32F103C8T6` |
| KiCad CLI yolu | `KICAD_CLI` · `kicad_common.py` |
| Raporlar | `build/check/<kart>/` · [Errata şablonu](templates/errata.md) |

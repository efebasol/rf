"""Araçların ortak kullandığı yardımcılar: kicad-cli'yi bulma, kartları listeleme."""

from __future__ import annotations

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parent.parent
HARDWARE_DIR = REPO_ROOT / "hardware"
LIB_DIR = HARDWARE_DIR / "lib"

SYM_LIB_NAME = "rf_symbols"
FP_LIB_NAME = "rf_footprints"
JLC_LIB_NAME = "rf_jlc"   # JLCImport bu isimle hardware/lib altına yazar
SYM_LIB_FILE = LIB_DIR / f"{SYM_LIB_NAME}.kicad_sym"
FP_LIB_DIR = LIB_DIR / f"{FP_LIB_NAME}.pretty"
MODELS_DIR = LIB_DIR / "3dmodels"

# Kart klasöründen (hardware/<kart>/) ortak lib'e giden göreli yol
MODEL_PATH_PREFIX = "${KIPRJMOD}/../lib/3dmodels/"


def find_kicad_cli() -> str:
    """kicad-cli'yi sırayla ortam değişkeninde, PATH'te ve varsayılan kurulum yerlerinde arar."""
    env = os.environ.get("KICAD_CLI")
    if env:
        return env

    found = shutil.which("kicad-cli")
    if found:
        return found

    candidates: list[Path] = []
    system = platform.system()
    if system == "Darwin":
        candidates.append(Path("/Applications/KiCad/KiCad.app/Contents/MacOS/kicad-cli"))
    elif system == "Windows":
        program_files = Path(os.environ.get("ProgramFiles", r"C:\Program Files"))
        candidates += sorted(program_files.glob("KiCad/*/bin/kicad-cli.exe"), reverse=True)

    for c in candidates:
        if c.exists():
            return str(c)

    sys.exit(
        "kicad-cli bulunamadı. KiCad 10 kurulu olmalı. "
        "Farklı bir yerdeyse KICAD_CLI ortam değişkeniyle yolunu ver."
    )


def find_boards(root: Path = HARDWARE_DIR) -> list[Path]:
    """İçinde .kicad_pro olan kart klasörlerini döndürür (lib hariç)."""
    boards = []
    for pro in sorted(root.glob("*/*.kicad_pro")):
        if pro.parent.name == "lib":
            continue
        boards.append(pro)
    return boards


def run(cmd: list[str], check: bool = True) -> subprocess.CompletedProcess:
    print("  $", " ".join(str(c) for c in cmd), flush=True)
    return subprocess.run(cmd, check=check)

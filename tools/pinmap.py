"""Excalidraw B4 ve B5'ten revB pin tablosunu üretir."""
import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "docs/architecture.excalidraw"
OUT = ROOT / "hardware/devboard/docs/pinmap.md"


def render(elements):
    labels = {e["id"]: e["text"].strip() for e in elements
              if e.get("text") and not e.get("isDeleted")}
    pins = {}
    for i in range(48):
        key = 616 + i * 3
        number = int(labels[f"tex{key:04}"])
        gpio, use = labels[f"tex{key+1:04}"].split(" · ", 1)
        pins[number] = (gpio, use)
    if set(pins) != set(range(1, 49)):
        raise ValueError("B4 bacak numaralarını kontrol et")
    lines = [
        "| STM32F103C8T6 · revB | [Excalidraw B4–B5](../../../docs/architecture.excalidraw) |",
        "|---|---|",
        "| Tasarım planı | [Netlist doğrulaması #17](https://github.com/efebasol/rf/issues/17) |",
        "| Otomatik üretim | `python3 tools/pinmap.py` |",
        "",
        "| Sinyal | Ra-01SH | RF1 · SPI1 | RF2 · SPI2 |",
        "|---|---|---|---|",
    ]
    for ids in ((814,815,817), (819,820,822), (824,825,827), (829,830,832),
                (833,834,836), (837,838,840), (841,842,844)):
        left, right, module = [labels[f"tex{j:04}"] for j in ids]
        pad, signal = module.split()
        for role, value in enumerate((left, right), 1):
            gpio, number = value.split()
            if pins[int(number.strip("()"))] != (gpio, f"RF{role} {signal}"):
                raise ValueError(f"B4 ve B5 uyuşmuyor — RF{role} {signal}")
        lines.append(f"| {signal} | {pad} | {left} | {right} |")
    lines += ["", "| Bacak | Pin | İşlev | Bacak | Pin | İşlev |", "|---|---|---|---|---|---|"]
    for n in range(1, 25):
        row = [str(n), *pins[n], str(n+24), *pins[n+24]]
        lines.append("| " + " | ".join(row) + " |")
    return "\n".join(lines) + "\n"


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    output = render(json.loads(SOURCE.read_text(encoding="utf-8"))["elements"])
    if args.check:
        if OUT.read_text(encoding="utf-8") != output:
            raise SystemExit("Pin tablosunu python3 tools/pinmap.py ile güncelle")
    else:
        OUT.write_text(output, encoding="utf-8")

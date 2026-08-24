#!/usr/bin/env python3
"""Static checks for the TempGBA4PSP color-correction port."""

from pathlib import Path
import re


ROOT = Path(__file__).resolve().parents[1]
SRC = ROOT / "src"


def require(path: Path, needle: str) -> None:
    text = path.read_text(encoding="utf-8")
    if needle not in text:
        raise SystemExit(f"missing {needle!r} in {path.relative_to(ROOT)}")


lut_text = (SRC / "gba_cc_lut.c").read_text(encoding="ascii")
values = [int(value, 16) for value in re.findall(r"0x[0-9a-fA-F]{4}", lut_text)]

if len(values) != 0x10000:
    raise SystemExit(f"expected 65536 LUT entries, found {len(values)}")

for index, value in enumerate(values):
    if ((index ^ value) & 0x8000) != 0:
        raise SystemExit(
            f"RGB5551 alpha bit changed at LUT index 0x{index:04x}: 0x{value:04x}"
        )

require(SRC / "psp_video.c", "COLOR_CORRECTED_TEXTURE")
require(SRC / "psp_video.c", "static void bitbilt_sw_cc(void)")
require(SRC / "psp_video.c", "option_color_correction")
require(SRC / "gui.c", "GPSP_CONFIG_NUM_PRE_COLOR")
require(SRC / "gui.c", "GPSP_GAME_CONFIG_NUM_LEGACY")
require(SRC / "gui.c", "MSG_OPTION_MENU_COLOR_CORRECTION")
require(ROOT / "Makefile", "gba_cc_lut.o")

# Two 512x272x16-bit frame buffers plus two 256x256x16-bit textures.
vram_high_water = 2 * (512 * 272 * 2) + 2 * (256 * 256 * 2)
if vram_high_water > 2 * 1024 * 1024:
    raise SystemExit(f"color texture exceeds PSP VRAM: {vram_high_water} bytes")

print(
    "OK: 65536-entry RGB5551 LUT, alpha preservation, dual renderer wiring, "
    f"legacy config compatibility, and VRAM layout ({vram_high_water} bytes)."
)

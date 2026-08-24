#!/usr/bin/env python3
"""Host-side checks for the UTF-8 source -> GBK runtime text pipeline."""

from pathlib import Path
import re
import sys


SOURCE = Path(__file__).resolve().parents[1]
TEXT = SOURCE / "src" / "text"
HEADERS = sorted(TEXT.glob("message_*.h"))


def fail(message: str) -> None:
    print(f"FAIL: {message}", file=sys.stderr)
    raise SystemExit(1)


def count_message_entries(text: str) -> int:
    count = 0
    for line in text.splitlines():
        code = line.split("//", 1)[0].strip()
        if code.endswith(",") and not code.startswith("}"):
            count += 1
    return count


if len(HEADERS) != 5:
    fail(f"expected 5 language headers, found {len(HEADERS)}")

message_h = (SOURCE / "src" / "message.h").read_text(encoding="utf-8")
try:
    enum_body = message_h.split("enum MESSAGE_ITEM", 1)[1].split("};", 1)[0]
except IndexError:
    fail("could not locate MESSAGE_ITEM enum")

enum_names = re.findall(r"^\s*([A-Z][A-Z0-9_]*)\s*,?\s*$", enum_body, re.M)
if not enum_names or enum_names[-1] != "MSG_END":
    fail("MESSAGE_ITEM does not end with MSG_END")
expected_entries = len(enum_names) - 1

for header in HEADERS:
    text = header.read_text(encoding="utf-8")
    bad_escape = re.search(r'\\(?![\\"abfnrtv0-7xuU])', text)
    if bad_escape:
        line = text.count("\n", 0, bad_escape.start()) + 1
        fail(f"{header.name}:{line} contains an invalid C escape sequence")

    try:
        runtime_bytes = text.encode("gbk")
    except UnicodeEncodeError as error:
        fail(f"{header.name} contains a character not representable in GBK: {error}")

    if runtime_bytes.decode("gbk") != text:
        fail(f"{header.name} does not round-trip through GBK")

    entries = count_message_entries(text)
    if entries != expected_entries:
        fail(f"{header.name} has {entries} entries; expected {expected_entries}")

makefile = (SOURCE / "Makefile").read_text(encoding="utf-8")
for token in (
    "-finput-charset=UTF-8",
    "-fexec-charset=GBK",
    "prx/cp_fix_gbk",
    "cp_fix_gbk.prx",
):
    if token not in makefile:
        fail(f"Makefile is missing {token}")

main_c = (SOURCE / "src" / "main.c").read_text(encoding="utf-8")
if "load_gbk_plugin();" not in main_c:
    fail("main.c does not load the GBK codepage plugin")

psp_video_c = (SOURCE / "src" / "psp_video.c").read_text(encoding="utf-8")
if "mh_print(" in psp_video_c:
    fail("psp_video.c still routes text through the Shift-JIS renderer")

font_c = (SOURCE / "src" / "gbkfont.c").read_text(encoding="ascii")
font_bytes = len(re.findall(r"0x[0-9A-Fa-f]{2}", font_c))
if font_bytes != 436896:
    fail(f"embedded GBK font has {font_bytes} bytes; expected 436896")

plugin_files = (
    SOURCE / "prx" / "cp_fix_gbk" / "main.c",
    SOURCE / "prx" / "cp_fix_gbk" / "Makefile",
    SOURCE / "prx" / "cp_fix_gbk" / "exports.exp",
)
for plugin_file in plugin_files:
    if not plugin_file.is_file():
        fail(f"missing plugin source: {plugin_file.relative_to(SOURCE)}")

print(
    f"OK: {len(HEADERS)} languages, {expected_entries} messages each, "
    f"all UTF-8 text round-trips through GBK; font and plugin wiring present."
)

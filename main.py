#!/usr/bin/env python3
"""Entry program for make.fun news-image-20261128.

Copies the bundled front-page image (entry.png, drawn in this session from
the world news of Saturday 28 November 2026) to the output directory,
verifying the image is whole before and after the copy. Standard library
only; no network; deterministic — every run writes the same bytes.
"""
import os
import struct
import sys
import zlib
from pathlib import Path

HERE = Path(__file__).resolve().parent
BUNDLED = HERE / "entry.png"
EXPECTED_SHA256 = "d63e54f5486fb5c87d3d8f1351ca2b06da75f1e6f7f2a7b3e1cb7335a82360ba"
EXPECTED_BYTES = 152991
PNG_MAGIC = b"\x89PNG\r\n\x1a\n"
WANT_W = 1024
WANT_H = 1024
MAX_BYTES = 1_048_576  # competition cap: image at most 1 MiB


def sha256_hex(data: bytes) -> str:
    import hashlib
    return hashlib.sha256(data).hexdigest()


def check_png(data: bytes) -> None:
    """Raise if `data` is not a whole 1024x1024 PNG."""
    if len(data) < 8 or data[:8] != PNG_MAGIC:
        raise ValueError("not a PNG (bad magic bytes)")
    if len(data) < 33:
        raise ValueError("PNG too short for an IHDR chunk")
    ihdr_len, ihdr_type = struct.unpack(">I4s", data[8:16])
    if ihdr_type != b"IHDR" or ihdr_len != 13:
        raise ValueError("first chunk is not a 13-byte IHDR")
    width, height = struct.unpack(">II", data[16:24])
    if (width, height) != (WANT_W, WANT_H):
        raise ValueError(f"image is {width}x{height}, want 1024x1024")
    # Walk every chunk, checking length and CRC, and require a closing IEND.
    pos = 8
    seen_iend = False
    while pos + 8 <= len(data):
        length, ctype = struct.unpack(">I4s", data[pos:pos + 8])
        end = pos + 8 + length + 4
        if end > len(data):
            raise ValueError(f"chunk {ctype!r} overruns the file")
        stored_crc = struct.unpack(">I", data[end - 4:end])[0]
        actual_crc = zlib.crc32(data[pos + 4:end - 4]) & 0xFFFFFFFF
        if stored_crc != actual_crc:
            raise ValueError(f"chunk {ctype!r} has a bad CRC")
        if ctype == b"IEND":
            if end != len(data):
                raise ValueError("trailing bytes after IEND")
            seen_iend = True
            break
        pos = end
    if not seen_iend:
        raise ValueError("PNG has no IEND chunk")


def main() -> int:
    raw = BUNDLED.read_bytes()
    if len(raw) > MAX_BYTES:
        raise SystemExit(
            f"bundled entry.png is {len(raw)} bytes, over the 1 MiB cap")
    if len(raw) != EXPECTED_BYTES:
        raise SystemExit(
            f"bundled entry.png is {len(raw)} bytes, expected {EXPECTED_BYTES}")
    if sha256_hex(raw) != EXPECTED_SHA256:
        raise SystemExit("bundled entry.png sha256 mismatch")
    check_png(raw)

    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.png"
    target.write_bytes(raw)

    placed = target.read_bytes()
    if placed != raw:
        raise SystemExit("placed copy differs from the bundled image")
    check_png(placed)
    print(f"wrote {target} ({len(placed)} bytes, sha256 {sha256_hex(placed)[:16]}...)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

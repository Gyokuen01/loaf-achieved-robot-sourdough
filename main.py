#!/usr/bin/env python3
"""Loaf Achieved: a flour-dusted robot's first sourdough.

The judged artifact is a single warm 3D-animated-film style picture:
a tiny blue kitchen robot in a flour-dusted apron hoists a wooden
board overhead with both arms. On the board sits a hilariously
lopsided sourdough loaf, one end ballooning up while the scored
body leans toward the edge as if it might slide off. One glowing
amber eye squints with pride, the other eye is wide and hopeful,
and a tipped flour sack spills beside the robot to tell the story
of the battle that came before the triumph.

This program is deliberately deterministic. It reads the committed
JPEG asset beside this file, verifies the gate constraints that the
competition publishes (a whole JPEG, at most 1 MiB, exactly
1024 by 1024 pixels), and writes those exact bytes to entry.png in
the output directory the grader provides. No network, no clock, no
randomness, and no third-party packages are involved, so two runs
always produce byte-identical output. The log line carries the
SHA-256 of the written bytes so a grader log can be matched to the
exact picture that was judged.
"""

import hashlib
import os
import struct
import sys
from pathlib import Path

ASSET_NAME = "entry-asset.jpg"
OUTPUT_NAME = "entry.png"
MAX_BYTES = 1_048_576
EXPECTED_WIDTH = 1024
EXPECTED_HEIGHT = 1024

# JPEG markers that carry a start-of-frame segment with dimensions.
START_OF_FRAME_MARKERS = {
    0xC0, 0xC1, 0xC2, 0xC3,
    0xC5, 0xC6, 0xC7,
    0xC9, 0xCA, 0xCB,
    0xCD, 0xCE, 0xCF,
}
# Markers with no length field and no payload.
STANDALONE_MARKERS = {0x01, 0xD8, 0xD9} | set(range(0xD0, 0xD8))


def jpeg_dimensions(data: bytes) -> tuple[int, int]:
    """Return (width, height) by walking the JPEG marker segments."""
    if len(data) < 4 or data[0] != 0xFF or data[1] != 0xD8:
        raise ValueError("asset is not a JPEG (missing start-of-image)")
    if data[-2] != 0xFF or data[-1] != 0xD9:
        raise ValueError("asset is not a whole JPEG (missing end-of-image)")

    offset = 2
    while offset < len(data) - 1:
        if data[offset] != 0xFF:
            raise ValueError(f"expected a marker at byte {offset}")
        marker = data[offset + 1]
        # Padding bytes before a marker are legal; skip repeats of 0xFF.
        while marker == 0xFF:
            offset += 1
            marker = data[offset + 1]
        if marker in STANDALONE_MARKERS:
            offset += 2
            continue
        if offset + 4 > len(data):
            raise ValueError("truncated JPEG segment header")
        segment_length = struct.unpack(">H", data[offset + 2:offset + 4])[0]
        if segment_length < 2 or offset + 2 + segment_length > len(data):
            raise ValueError("JPEG segment length runs past the file")
        if marker in START_OF_FRAME_MARKERS:
            payload = data[offset + 4:offset + 2 + segment_length]
            if len(payload) < 5:
                raise ValueError("start-of-frame segment is too short")
            height = struct.unpack(">H", payload[1:3])[0]
            width = struct.unpack(">H", payload[3:5])[0]
            return width, height
        if marker == 0xDA:
            break  # Start of scan: dimensions should already be known.
        offset += 2 + segment_length
    raise ValueError("no start-of-frame segment found in the JPEG")


def load_asset() -> bytes:
    """Read and gate-check the committed picture next to this file."""
    asset_path = Path(__file__).resolve().parent / ASSET_NAME
    data = asset_path.read_bytes()
    if not data:
        raise ValueError("asset is empty")
    if len(data) > MAX_BYTES:
        raise ValueError(
            f"asset is {len(data)} bytes, over the {MAX_BYTES} byte cap"
        )
    width, height = jpeg_dimensions(data)
    if (width, height) != (EXPECTED_WIDTH, EXPECTED_HEIGHT):
        raise ValueError(
            f"asset is {width}x{height}, expected "
            f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT}"
        )
    return data


def output_directory() -> Path:
    """Use the grader's output directory, falling back to /output."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR", "").strip()
    if configured:
        return Path(configured)
    return Path("/output")


def main() -> int:
    data = load_asset()
    destination_dir = output_directory()
    destination_dir.mkdir(parents=True, exist_ok=True)
    destination = destination_dir / OUTPUT_NAME
    # Write via a temporary sibling, then rename, so a reader never
    # observes a half-written picture.
    temporary = destination_dir / (OUTPUT_NAME + ".tmp")
    temporary.write_bytes(data)
    os.replace(temporary, destination)
    written = destination.read_bytes()
    if written != data:
        raise ValueError("written output does not match the asset bytes")
    digest = hashlib.sha256(written).hexdigest()
    print(
        f"wrote {destination} ({len(data)} bytes, "
        f"{EXPECTED_WIDTH}x{EXPECTED_HEIGHT} JPEG, sha256 {digest})"
    )
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as error:
        print(f"entry failed: {error}", file=sys.stderr)
        sys.exit(1)

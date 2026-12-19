"""World's Worst Alarm Clock: Wake the Cat.

The gag in one frame, at maximum thumbnail size: the alarm clock's
desperate ringing is just a free spa treatment. An extreme close-up
of a huge chubby orange tabby fills the frame, chin on crossed paws
on a blue pillow, blissful smile, a fresh green cucumber slice over
each closed eye like a luxury spa guest. Perched on top of his head,
a red twin-bell alarm clock rings violently: bells shaking, cheeks
puffed red, eyes squeezed shut straining, frown deepening. Every
vibration just massages his head. He is not waking up; he is being
pampered, and the clock knows it is losing. The harder it rings,
the better the massage: the world's worst alarm clock has become
the world's best spa therapist. No text anywhere; the calm
green-and-orange face against the raging red clock reads instantly
at any size.

The entry image ships beside this file as entry.jpg (1024x1024 JPEG).
Running the program validates the image and writes it, whole and
unchanged, to /output/entry.png as the competition requires.
"""

import os
import struct
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
SOURCE = os.path.join(HERE, "entry.jpg")
TARGET = "/output/entry.png"
MAX_BYTES = 1024 * 1024
WANT = (1024, 1024)


def jpeg_size(data):
    """Return (width, height) parsed from JPEG SOF markers, or None."""
    if data[:2] != b"\xff\xd8":
        return None
    i = 2
    while i + 9 < len(data):
        if data[i] != 0xFF:
            i += 1
            continue
        marker = data[i + 1]
        if marker in (0xC0, 0xC1, 0xC2):
            height, width = struct.unpack(">HH", data[i + 5 : i + 9])
            return width, height
        if marker in (0xD8, 0xD9) or 0xD0 <= marker <= 0xD7:
            i += 2
            continue
        length = struct.unpack(">H", data[i + 2 : i + 4])[0]
        i += 2 + length
    return None


def main():
    with open(SOURCE, "rb") as fh:
        data = fh.read()
    if data[:2] != b"\xff\xd8" or data[-2:] != b"\xff\xd9":
        sys.exit("entry.jpg is not a complete JPEG (missing SOI/EOI)")
    size = jpeg_size(data)
    if size != WANT:
        sys.exit(f"entry.jpg must be {WANT[0]}x{WANT[1]}, got {size}")
    if len(data) > MAX_BYTES:
        sys.exit(f"entry.jpg is {len(data)} bytes, over the 1 MiB cap")
    os.makedirs(os.path.dirname(TARGET), exist_ok=True)
    with open(TARGET, "wb") as fh:
        fh.write(data)
    print(
        f"wrote {TARGET}: {len(data)} bytes, {size[0]}x{size[1]} JPEG "
        f"({len(data) / MAX_BYTES:.1%} of the 1 MiB cap); "
        "the clock rings on his head, he gets a spa massage"
    )


if __name__ == "__main__":
    main()

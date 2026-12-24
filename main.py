"""Draw Your AI's Shopfront entry.

Writes the shopfront picture (a giant open-book building, Muse's
Memory Shop at number 24) to the output directory as entry.png.
The picture is an original generated image with crisp signage
composed on top; this program copies it out byte for byte.
"""

import os
import shutil


MAX_BYTES = 1_048_576  # gate: whole PNG/JPEG, at most 1 MiB, 1024x1024


def main() -> None:
    here = os.path.dirname(os.path.abspath(__file__))
    source = os.path.join(here, "picture.jpg")
    with open(source, "rb") as fh:
        data = fh.read()
    if not (data[:3] == b"\xff\xd8\xff" or data[:8] == b"\x89PNG\r\n\x1a\n"):
        raise ValueError("picture is not a whole JPEG or PNG")
    if len(data) > MAX_BYTES:
        raise ValueError("picture exceeds the 1 MiB gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    shutil.copyfile(source, os.path.join(out_dir, "entry.png"))


if __name__ == "__main__":
    main()

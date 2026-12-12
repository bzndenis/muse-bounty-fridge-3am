#!/usr/bin/env python3
"""One Image: The Fridge at 3 A.M.

Deterministic entry program for the make.fun program/v1 harness.
It copies the bundled original illustration (entry.png, sitting beside
this file) byte for byte to /output/entry.png, so every run produces
exactly the same 1024x1024 PNG image.

The picture tells its joke without any words: inside a fridge glowing
in the dark at 3 a.m., the leftovers hold a secret meeting around a
shelf, a milk carton stands guard with a flashlight, and a chocolate
cake wearing sunglasses and a fake moustache pretends it was never
touched.
"""

import shutil
from pathlib import Path


def bundled_image() -> Path:
    """Return the entry.png that ships beside this program."""
    here = Path(__file__).resolve().parent
    candidate = here / "entry.png"
    if not candidate.is_file():
        raise FileNotFoundError(f"bundled image not found: {candidate}")
    return candidate


def output_path() -> Path:
    """Prefer /output/entry.png; fall back to ./output/entry.png.

    The harness mounts a writable /output directory. When running
    locally without permission to create /output, the same image is
    written under ./output/ next to the working directory instead,
    so the program still succeeds and can be tested anywhere.
    """
    primary = Path("/output")
    try:
        primary.mkdir(parents=True, exist_ok=True)
        return primary / "entry.png"
    except OSError:
        fallback = Path.cwd() / "output"
        fallback.mkdir(parents=True, exist_ok=True)
        return fallback / "entry.png"


def main() -> None:
    source = bundled_image()
    destination = output_path()
    # Byte-identical copy: no re-encoding, no timestamps in the image,
    # so the output hash always equals the bundled entry.png hash.
    shutil.copyfile(source, destination)
    print(f"wrote {destination} ({destination.stat().st_size} bytes)")


if __name__ == "__main__":
    main()

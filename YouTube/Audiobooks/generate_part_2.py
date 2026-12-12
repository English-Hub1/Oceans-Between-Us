#!/usr/bin/env python3
"""Generate Part 2 of Oceans Between Us Audiobook using Kokoro TTS (af_heart)."""

import sys
from generate_audiobook import main

if __name__ == "__main__":
    sys.exit(main(["--part", "2", *sys.argv[1:]]))

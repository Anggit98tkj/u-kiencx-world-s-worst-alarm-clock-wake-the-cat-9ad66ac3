#!/usr/bin/env python3
"""Copy the original entry image beside this file to /output/entry.png (stdlib only)."""
import os
import shutil

here = os.path.dirname(os.path.abspath(__file__))
os.makedirs("/output", exist_ok=True)
shutil.copyfile(os.path.join(here, "entry.png"), "/output/entry.png")

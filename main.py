#!/usr/bin/env python3
import os

TEXT = "I've scheduled the apology for Monday, but the damage report is already in your inbox."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(TEXT)
# rev 7

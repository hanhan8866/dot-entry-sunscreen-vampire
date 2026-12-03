"""Entry program for make.fun: writes the one-line sunscreen pitch to /output/entry.txt.
Deterministic, stdlib only, no network, no clock, no files outside the repo.
The line is a single line of 156 characters, inside the 1-199 gate.
"""
import os

LINE = 'SPF 50, dermatologist-tested and sweat-proof — the only sunscreen that lets you watch the sunrise without bursting into ash and apologising to the curtains.'

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)

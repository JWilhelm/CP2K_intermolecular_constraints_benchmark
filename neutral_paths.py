#!/usr/bin/env python3
"""Replace the cluster account name and the scratch path in all text files of this folder by neutral words."""
import pathlib
import re

ACCOUNT = "eprop" + "2d1"
for path in sorted(pathlib.Path(__file__).resolve().parent.rglob("*")):
    if not path.is_file() or ".git" in path.parts:
        continue
    text = path.read_bytes().decode("latin-1")
    neutral = re.sub(r"/scratch/hpc-prf-\w+/" + ACCOUNT + r"_\w+", "/scratch/...", text)
    neutral = re.sub(r"/scratch/hpc-prf-\w+", "/scratch/...", neutral).replace(ACCOUNT, "user")
    if neutral != text:
        path.write_bytes(neutral.encode("latin-1"))

#!/usr/bin/env python3
"""Ganti SITE_URL di semua file dengan alamat situs sebenarnya.
Contoh: python3 set-domain.py https://dinoone-store.namaakun.workers.dev
"""
import sys, pathlib
if len(sys.argv) != 2 or not sys.argv[1].startswith("http"):
    sys.exit("Pakai: python3 set-domain.py https://alamat-situsmu")
url = sys.argv[1].rstrip("/")
host = url.split("://", 1)[1]
n = 0
for p in pathlib.Path("public").rglob("*"):
    if p.suffix in {".html", ".xml", ".txt"}:
        s = p.read_text(encoding="utf-8")
        if "SITE_URL" in s:
            p.write_text(s.replace("https://SITE_URL", url).replace("SITE_URL", host), encoding="utf-8")
            n += 1
print(f"{n} file diperbarui ke {url}")

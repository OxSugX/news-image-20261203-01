#!/usr/bin/env python3
"""Salin entry.png di samping skrip ini ke folder keluaran Make.fun.

Folder keluaran dibaca dari MAKEFUN_OUTPUT_DIR, lalu MAKEFUN_OUTPUT,
dan terakhir jatuh ke /output. Program ini hanya menulis satu berkas
(entry.png) di dalam folder tersebut dan mengubah izin berkas itu saja.
Tidak ada jaringan, tidak ada acak, tidak ada efek samping lain.
"""

import hashlib
import os
import sys

CHUNK = 1024 * 1024


def cari_folder_keluaran():
    """Pilih folder keluaran dari environment, dengan urutan prioritas."""
    for kunci in ("MAKEFUN_OUTPUT_DIR", "MAKEFUN_OUTPUT"):
        nilai = os.environ.get(kunci)
        if nilai:
            return nilai
    return "/output"


def sidik_jari(nama_berkas):
    """Hitung SHA-256 hex dari sebuah berkas biner, dibaca per potongan."""
    pencatat = hashlib.sha256()
    with open(nama_berkas, "rb") as pegangan:
        while True:
            potongan = pegangan.read(CHUNK)
            if not potongan:
                break
            pencatat.update(potongan)
    return pencatat.hexdigest()


def salin_dan_hitung(asal, tujuan):
    """Salin berkas biner per potongan; kembalikan jumlah byte yang disalin."""
    total = 0
    with open(asal, "rb") as masuk, open(tujuan, "wb") as keluar:
        while True:
            potongan = masuk.read(CHUNK)
            if not potongan:
                break
            keluar.write(potongan)
            total += len(potongan)
    return total


def jalan():
    folder_skrip = os.path.dirname(os.path.abspath(__file__))
    sumber = os.path.join(folder_skrip, "entry.png")

    if not os.path.isfile(sumber):
        print(f"error: berkas sumber tidak ditemukan: {sumber}", file=sys.stderr)
        return 1

    folder_tujuan = cari_folder_keluaran()
    hasil = os.path.join(folder_tujuan, "entry.png")

    jumlah_byte = salin_dan_hitung(sumber, hasil)
    os.chmod(hasil, 0o644)

    sidik_asal = sidik_jari(sumber)
    sidik_hasil = sidik_jari(hasil)
    if sidik_asal != sidik_hasil:
        print("error: SHA-256 berkas hasil tidak sama dengan berkas sumber",
              file=sys.stderr)
        return 1

    print(hasil)
    print(jumlah_byte)
    print(sidik_hasil)
    return 0


if __name__ == "__main__":
    sys.exit(jalan())

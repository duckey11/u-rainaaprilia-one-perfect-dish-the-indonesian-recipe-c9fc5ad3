#!/usr/bin/env python3
"""One Perfect Dish: The Indonesian Recipe Bounty.

Writes a single Indonesian recipe (Rawon Surabaya) to /output/entry.txt.
Deterministic, stdlib-only, no network, no randomness, no clock.
"""

import os

TEXT = (
    "RAWON SURABAYA, sup daging sapi hitam khas Surabaya, Jawa Timur.\n"
    "\n"
    "Bahan: 500 gram daging sapi sandung lamur, 4 buah keluak yang dipecah "
    "dan direndam air panas lalu daging hitamnya dihaluskan, 2 liter air, "
    "8 siung bawang merah, 5 siung bawang putih, 3 butir kemiri sangrai, "
    "1 sendok teh kunyit bubuk, 2 batang serai digeprek, 3 lembar daun "
    "jeruk, 1 ruas lengkuas, 1 sendok teh garam, 1 sendok teh gula, tauge "
    "pendek dan sambal sebagai pelengkap.\n"
    "\n"
    "Cara: rebus daging dalam 2 liter air dengan api kecil selama 2,5 jam "
    "sampai empuk, lalu potong-potong. Haluskan bawang merah, bawang putih, "
    "kemiri, kunyit, dan daging keluak, tumis sampai harum dan pecah minyak "
    "sekitar 8 menit. Masukkan bumbu, serai, daun jeruk, dan lengkuas ke "
    "kuah, masak 20 menit lagi, bumbui garam dan gula.\n"
    "\n"
    "Kuah hitam pekat dari keluak, gurih earthy, daging empuk yang lepas "
    "dari serat, tauge renyah dan sambal pedas menyeimbangkan setiap suapan."
)


def main():
    os.makedirs("/output", exist_ok=True)
    path = "/output/entry.txt"
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()

"""Apakah semua air sama? -- satu baris jawaban.

Program ini menulis satu baris jawaban ke /output/entry.txt:
apakah semua air sama, dan kenapa. Satu baris, maksimal 140 karakter,
UTF-8, tanpa baris tambahan.
"""

import os

# Jawaban satu baris: hujan jatuh dari langit, air mata dari hati.
# Sama-sama basah, beda cerita -- jadi tidak, tidak semua air sama.
ANSWER = "Tidak \u2014 air hujan jatuh dari langit, air mata jatuh dari hati; sama-sama basah, beda cerita."


def main() -> None:
    text = ANSWER.strip()
    if not (1 <= len(text) <= 140):
        raise ValueError("jawaban harus 1-140 karakter, got %d" % len(text))
    if "\n" in text or "\r" in text:
        raise ValueError("jawaban harus satu baris")
    os.makedirs("/output", exist_ok=True)
    # Tulis tepat satu baris, tanpa newline di akhir: gate menghitung
    # karakter 1-140 dan menolak teks yang hanya whitespace.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(text)


if __name__ == "__main__":
    main()

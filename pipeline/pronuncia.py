"""Confronta la pronuncia inglese vera con quella che leggerà la voce italiana. Nessun LLM.

Uso:
    python pipeline/pronuncia.py puntate/AAAA-MM-GG       # tutte le voci di pronunce.yaml della puntata
    python pipeline/pronuncia.py "retention=ritènscion"   # prove libere: parola=grafia

Per ogni voce: IPA inglese (espeak-ng en-us) e IPA della grafia registrata (espeak-ng it).
"""
from __future__ import annotations

import shutil
import subprocess
import sys
from pathlib import Path

import yaml


def ipa(lingua: str, testo: str) -> str:
    r = subprocess.run(["espeak-ng", "-v", lingua, "-q", "--ipa", "--", testo], capture_output=True, text=True, check=True)
    return " ".join(r.stdout.split())


def main(argv: list[str]) -> int:
    if not argv:
        print(__doc__)
        return 2
    if not shutil.which("espeak-ng"):
        print("espeak-ng non è ancora installato: attendi la fine di `setup.sh tts`.")
        return 1
    if "=" in argv[0]:
        voci = dict(a.split("=", 1) for a in argv)
    else:
        f = Path(argv[0]) / "pronunce.yaml"
        voci = (yaml.safe_load(f.read_text(encoding="utf-8")) if f.exists() else {}) or {}
    for parola, grafia in voci.items():
        print(f"{parola:24} inglese {ipa('en-us', str(parola)):26} voce {ipa('it', str(grafia)):26} «{grafia}»")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

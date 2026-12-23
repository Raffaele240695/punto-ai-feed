"""Sceglie la grafia di ogni parola nuova facendola leggere alla voce del podcast. Nessun LLM.

Uso:
    python pipeline/prova_pronunce.py puntate/AAAA-MM-GG

Legge puntate/<DATA>/grafie.yaml:   "DeepSeek": ["dip sik", "Dipsik"]
Per ogni parola prova le grafie proposte e la parola originale: la voce le legge in due frasi, un riconoscitore
vocale (Whisper, in locale) le trascrive, vince la grafia capita meglio. A parità vince la prima proposta.
Scrive le vincitrici in puntate/<DATA>/pronunce.yaml, senza toccare le voci già presenti.
"""
from __future__ import annotations

import logging
import os
import re
import sys
import tempfile
from difflib import SequenceMatcher
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
FRASI = ("Oggi parliamo di {}, una novità della settimana.", "Secondo gli esperti, {} è molto importante.")
MAX_PROPOSTE = 3


def norma(t: str) -> str:
    return re.sub(r"[\W_]", "", t.lower())


def somiglianza(parola: str, trascrizione: str) -> float:
    """1.0 se la parola compare nella trascrizione, altrimenti la somiglianza del tratto più vicino."""
    p, t = norma(parola), norma(trascrizione)
    if not p or p in t:
        return 1.0
    return max((SequenceMatcher(None, p, t[i:i + n]).ratio()
                for n in range(max(1, len(p) - 1), len(p) + 2) for i in range(max(1, len(t) - n + 1))), default=0.0)


def scegli(punteggi: list[tuple[str, float]], margine: float = 0.05) -> str:
    """La migliore; una grafia successiva deve superare la prima di un margine, per non inseguire il caso."""
    migliore, voto = punteggi[0]
    for grafia, v in punteggi[1:]:
        if v > voto + margine:
            migliore, voto = grafia, v
    return migliore


def main(argv: list[str]) -> int:
    if len(argv) != 1:
        print(__doc__)
        return 2
    logging.disable(logging.INFO)
    os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
    ep = Path(argv[0]).resolve()
    grafie = yaml.safe_load((ep / "grafie.yaml").read_text(encoding="utf-8")) or {}
    f_pron = ep / "pronunce.yaml"
    pronunce = (yaml.safe_load(f_pron.read_text(encoding="utf-8")) if f_pron.exists() else {}) or {}

    import numpy as np
    import soundfile as sf
    from faster_whisper import WhisperModel
    from scipy.signal import resample_poly
    from tts import get_engine

    config = yaml.safe_load((ROOT / "config.yaml").read_text(encoding="utf-8"))
    voce = get_engine(config)
    orecchio = WhisperModel("small", device="cpu", compute_type="int8")

    def voto(parola: str, grafia: str, wav: Path) -> float:
        tot = 0.0
        for frase in FRASI:
            voce.synthesize(frase.format(grafia), wav)
            audio, sr = sf.read(wav, dtype="float32")
            audio = resample_poly(audio, 16000, sr).astype(np.float32)
            testo = "".join(s.text for s in orecchio.transcribe(audio, language="it", beam_size=1)[0])
            tot += somiglianza(parola, testo)
        return tot / len(FRASI)

    with tempfile.TemporaryDirectory() as tmp:
        for parola, proposte in grafie.items():
            parola = str(parola)
            if parola in pronunce:
                continue
            proposte = [proposte] if isinstance(proposte, str) else [str(x) for x in proposte or []]
            prove = list(dict.fromkeys([*proposte[:MAX_PROPOSTE], parola]))
            punteggi = [(g, voto(parola, g, Path(tmp) / "p.wav")) for g in prove]
            pronunce[parola] = scegli(punteggi)
            # Salva a ogni parola: se la run si interrompe, si riprende da dove era.
            f_pron.write_text(yaml.safe_dump(pronunce, allow_unicode=True, sort_keys=False, default_style='"'),
                              encoding="utf-8")
            print(f"{parola}: «{pronunce[parola]}»  " + "  ".join(f"{g}={v:.2f}" for g, v in punteggi), flush=True)
    print("FINE prova pronunce")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))

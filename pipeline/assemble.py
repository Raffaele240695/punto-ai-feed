"""Assemblaggio audio (sez. 8.3): chunk wav -> mp3 finale, loudness -16 LUFS,
tag ID3. Deterministico, senza LLM.
"""
from __future__ import annotations

import logging
import shutil
import subprocess
import tempfile
from pathlib import Path
from typing import Any

logger = logging.getLogger(__name__)


def _require(cmd: str) -> None:
    if shutil.which(cmd) is None:
        raise RuntimeError(
            f"'{cmd}' non trovato nel PATH. Installa le dipendenze di sistema: "
            "brew install espeak-ng ffmpeg"
        )


def assemble_episode(
    paragraphs: list[list[Path]],
    out_mp3: Path,
    config: dict[str, Any],
    tags: dict[str, str],
) -> None:
    """Concatena i chunk in un mp3 finale normalizzato e taggato.

    `paragraphs`: lista di paragrafi; ogni paragrafo è la lista dei wav dei suoi
    sotto-chunk (nell'ordine di lettura).
    """
    from pydub import AudioSegment  # import ritardato

    _require("ffmpeg")

    audio_cfg = config.get("audio", {})
    pausa_par = int(audio_cfg.get("pausa_tra_paragrafi_ms", 500))
    pausa_frasi = int(audio_cfg.get("pausa_tra_frasi_ms", 200))
    bitrate = str(audio_cfg.get("bitrate", "112k"))
    lufs = int(audio_cfg.get("loudness_lufs", -16))

    silence_par = AudioSegment.silent(duration=pausa_par)
    silence_frase = AudioSegment.silent(duration=pausa_frasi)

    logger.info("Assemblo %d paragrafi (pausa par=%dms, frase=%dms)",
                len(paragraphs), pausa_par, pausa_frasi)

    combined = AudioSegment.empty()
    for pi, sub_chunks in enumerate(paragraphs):
        if not sub_chunks:
            continue
        for si, wav in enumerate(sub_chunks):
            seg = AudioSegment.from_wav(str(wav))
            if si > 0:
                combined += silence_frase
            combined += seg
        if pi < len(paragraphs) - 1:
            combined += silence_par

    combined = combined.set_channels(1)  # mono

    with tempfile.TemporaryDirectory() as td:
        raw_wav = Path(td) / "raw.wav"
        norm_wav = Path(td) / "norm.wav"
        combined.export(str(raw_wav), format="wav")

        # Normalizzazione loudness a standard podcast, mono.
        logger.info("Normalizzo loudness a %d LUFS (ffmpeg loudnorm)", lufs)
        subprocess.run(
            [
                "ffmpeg", "-y", "-i", str(raw_wav),
                "-af", f"loudnorm=I={lufs}:TP=-1.5:LRA=11",
                "-ar", "44100", "-ac", "1",
                str(norm_wav),
            ],
            check=True,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )

        out_mp3.parent.mkdir(parents=True, exist_ok=True)
        norm = AudioSegment.from_wav(str(norm_wav))
        norm.export(str(out_mp3), format="mp3", bitrate=bitrate,
                    parameters=["-ar", "44100", "-ac", "1"])

    _write_id3(out_mp3, tags)
    logger.info("Mp3 esportato: %s", out_mp3)


def _write_id3(mp3_path: Path, tags: dict[str, str]) -> None:
    from mutagen.id3 import ID3, TIT2, TALB, TPE1, TDRC, COMM, ID3NoHeaderError

    try:
        id3 = ID3(str(mp3_path))
    except ID3NoHeaderError:
        id3 = ID3()

    if tags.get("titolo"):
        id3["TIT2"] = TIT2(encoding=3, text=tags["titolo"])
    if tags.get("album"):
        id3["TALB"] = TALB(encoding=3, text=tags["album"])
    if tags.get("artista"):
        id3["TPE1"] = TPE1(encoding=3, text=tags["artista"])
    if tags.get("anno"):
        id3["TDRC"] = TDRC(encoding=3, text=str(tags["anno"]))
    if tags.get("descrizione"):
        id3["COMM"] = COMM(encoding=3, lang="ita", desc="",
                           text=tags["descrizione"])
    id3.save(str(mp3_path))

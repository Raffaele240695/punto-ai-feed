"""Interfaccia TTS + implementazione KokoroEngine (sez. 8.2).

La pipeline è deterministica e senza LLM. Il motore TTS è astratto dietro
il Protocol `TTSEngine` per predisporre engine futuri (qwen3, fish,
elevenlabs) senza toccare il resto della pipeline.
"""
from __future__ import annotations

import logging
import os
from pathlib import Path
from typing import Any, Protocol

logger = logging.getLogger(__name__)

# Voci italiane note di Kokoro (lang_code 'i'). I nomi reali vanno verificati
# a runtime in Fase 0: se cambiano, aggiorna questa lista.
ITALIAN_VOICES: tuple[str, ...] = ("if_sara", "im_nicola")


class TTSEngine(Protocol):
    """Contratto minimo per un motore TTS."""

    def synthesize(self, text: str, out_wav: Path) -> None: ...


def list_italian_voices() -> list[str]:
    """Elenca le voci italiane disponibili.

    Prova a leggere l'elenco reale dei voice file scaricati da Kokoro; se non
    riesce, ricade sui nomi noti in ITALIAN_VOICES.
    """
    discovered: set[str] = set()
    try:  # pragma: no cover - dipende dall'ambiente Kokoro
        from kokoro.pipeline import KPipeline  # type: ignore

        # Le voci italiane iniziano con 'i' (if_ = femminile, im_ = maschile).
        cfg = getattr(KPipeline, "LANG_CODES", {})
        if "i" in cfg:
            logger.debug("Kokoro riconosce lang_code 'i' (italiano).")
    except Exception as exc:  # pragma: no cover
        logger.debug("Impossibile interrogare Kokoro per le voci: %s", exc)

    # Prova a scansionare la cache Hugging Face dei voice tensor.
    try:  # pragma: no cover
        from huggingface_hub import scan_cache_dir  # type: ignore

        cache = scan_cache_dir()
        for repo in cache.repos:
            for rev in repo.revisions:
                for f in rev.files:
                    name = Path(f.file_name).stem
                    if name.startswith(("if_", "im_")):
                        discovered.add(name)
    except Exception as exc:  # pragma: no cover
        logger.debug("Scansione cache voci non riuscita: %s", exc)

    # Unione: le voci note sono il pavimento autoritativo (potrebbero non
    # essere ancora scaricate in cache), la scansione può solo aggiungerne.
    return sorted(set(ITALIAN_VOICES) | discovered)


class KokoroEngine:
    """Motore TTS Kokoro (unico per l'MVP)."""

    def __init__(self, lang_code: str, voice: str, speed: float = 1.0) -> None:
        # Download classico da Hugging Face, senza Xet (vedi setup.sh).
        os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
        # Import ritardato: kokoro (e numpy/soundfile) servono solo a runtime.
        from kokoro import KPipeline  # type: ignore

        self._sf = __import__("soundfile")
        self._np = __import__("numpy")

        self.lang_code = lang_code
        self.voice = voice
        self.speed = speed

        self._validate_voice(voice)
        logger.info("Inizializzo KokoroEngine (lang=%s, voce=%s, speed=%s)",
                    lang_code, voice, speed)
        self.pipeline = KPipeline(lang_code=lang_code)  # 'i' = italiano

    def _validate_voice(self, voice: str) -> None:
        if voice in ("SCEGLIERE_IN_FASE_0", "", None):
            raise ValueError(
                "Voce non configurata. Esegui la Fase 0 "
                "(python pipeline/test_voce.py), ascolta i sample e imposta "
                "tts.kokoro.voice in config.yaml. "
                f"Voci italiane note: {', '.join(ITALIAN_VOICES)}."
            )
        available = list_italian_voices()
        if available and voice not in available:
            raise ValueError(
                f"Voce '{voice}' non trovata tra le voci italiane disponibili: "
                f"{', '.join(available)}. Correggi tts.kokoro.voice in config.yaml."
            )

    def synthesize(self, text: str, out_wav: Path) -> None:
        chunks = []
        for _, _, audio in self.pipeline(text, voice=self.voice, speed=self.speed):
            chunks.append(audio)
        if not chunks:
            raise RuntimeError(f"Nessun audio prodotto per il testo: {text[:60]!r}...")
        out_wav.parent.mkdir(parents=True, exist_ok=True)
        self._sf.write(str(out_wav), self._np.concatenate(chunks), 24000)


class PocketEngine:
    """Motore Pocket TTS di Kyutai (CPU, voci italiane). Pesi CC BY 4.0: serve l'attribuzione nel feed."""

    def __init__(self, language: str, voice: str) -> None:
        os.environ.setdefault("HF_HUB_DISABLE_XET", "1")
        from pocket_tts import TTSModel  # type: ignore

        self._sf = __import__("soundfile")
        logger.info("Inizializzo PocketEngine (lingua=%s, voce=%s)", language, voice)
        self.model = TTSModel.load_model(language=language)
        self.state = self.model.get_state_for_audio_prompt(voice)

    def synthesize(self, text: str, out_wav: Path) -> None:
        audio = self.model.generate_audio(self.state, text).numpy()
        if not len(audio):
            raise RuntimeError(f"Nessun audio prodotto per il testo: {text[:60]!r}...")
        out_wav.parent.mkdir(parents=True, exist_ok=True)
        self._sf.write(str(out_wav), audio, self.model.sample_rate)


def get_engine(config: dict[str, Any]) -> TTSEngine:
    """Factory: costruisce il motore TTS in base a config['tts']['engine']."""
    tts_cfg = config.get("tts", {})
    engine = tts_cfg.get("engine", "kokoro")

    if engine == "kokoro":
        k = tts_cfg.get("kokoro", {})
        return KokoroEngine(
            lang_code=k.get("lang_code", "i"),
            voice=k.get("voice", ""),
            speed=float(k.get("speed", 1.0)),
        )

    if engine == "pocket":
        k = tts_cfg.get("pocket", {})
        return PocketEngine(language=k.get("language", "italian"), voice=k.get("voice", "giovanni"))

    raise NotImplementedError(
        f"Engine TTS '{engine}' non ancora implementato. "
        "Sono supportati 'kokoro' e 'pocket'. "
        "Engine futuri (qwen3, fish, elevenlabs) vanno aggiunti qui dietro "
        "l'interfaccia TTSEngine, senza modificare il resto della pipeline."
    )

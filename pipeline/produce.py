"""Produzione di una puntata di "Il punto sull'AI". Deterministico, senza LLM.

Uso:
    python pipeline/produce.py puntate/AAAA-MM-GG             # produce e aggiorna il feed
    python pipeline/produce.py puntate/AAAA-MM-GG --verifica  # solo controlli, niente audio

Input nella cartella della puntata: script.md, shownotes.md, notizie.yaml.
Flusso: controlli -> pronunce -> chunk -> TTS (con ripresa) -> mp3 in docs/episodes
-> episodes.yaml + feed.xml (con retention) -> storico.yaml.
Derivato da Podcast/pipeline/produce.py. Se un passo fallisce, feed e storico non vengono toccati.
"""
from __future__ import annotations

import logging
import re
import sys
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

import frontmatter
import yaml

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "docs"
sys.path.insert(0, str(ROOT / "pipeline"))

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s",
                    datefmt="%H:%M:%S")
logger = logging.getLogger("produce")

MAX_CHUNK_CHARS = 350
DATA_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


class ErroreVerifica(Exception):
    pass


def load_yaml(path: Path) -> dict[str, Any]:
    if not path.exists():
        return {}
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f) or {}


def apply_pronunce(text: str, pronunce: dict[str, str]) -> str:
    """Sostituisce solo parole intere, in un solo passaggio, dalle voci più lunghe alle più corte.

    Le voci scritte tutte in minuscolo valgono anche con l'iniziale maiuscola o tutte maiuscole
    ("chip" copre "Chip"); le altre (sigle, nomi propri) sono case-sensitive.
    """
    if not pronunce:
        return text
    esatte = {k: v for k, v in pronunce.items() if k != k.lower()}
    libere = {k: v for k, v in pronunce.items() if k == k.lower()}
    chiavi = sorted(pronunce, key=len, reverse=True)
    pattern = re.compile(
        r"(?<!\w)(" + "|".join(re.escape(k) if k in esatte else "(?i:" + re.escape(k) + ")" for k in chiavi) + r")(?!\w)"
    )

    def sostituisci(m: re.Match[str]) -> str:
        parola = m.group(0)
        if parola in esatte:
            return esatte[parola]
        return libere.get(parola.lower(), parola)

    return pattern.sub(sostituisci, text)


def carica_pronunce(ep_dir: Path) -> dict[str, str]:
    """Dal meno al più autorevole: puntate precedenti, dizionario generale, puntata corrente.

    Così ogni parola registrata in una puntata resta valida per tutte le successive. Le voci diverse da kokoro
    leggono le grafie a modo loro: pronunce-<motore>.yaml corregge il dizionario generale per quella voce.
    """
    motore = load_yaml(ROOT / "config.yaml").get("tts", {}).get("engine", "kokoro")
    pronunce: dict[str, str] = {}
    precedenti = sorted(p for p in (ROOT / "puntate").glob("*/pronunce.yaml") if p.parent.name < ep_dir.name)
    for f in (*precedenti, ROOT / "pronunce.yaml", ROOT / f"pronunce-{motore}.yaml", ep_dir / "pronunce.yaml"):
        pronunce.update({str(k): str(v) for k, v in load_yaml(f).items()})
    return pronunce


NUMERO_RE = re.compile(
    r"(?:cent|mil|due|tre|quattro|cinque|sei|sette|otto|nove|dieci|undici|dodici|tredici|quattordici|quindici|sedici"
    r"|dicias?sette|diciotto|diciannove|vent|trent|quarant|cinquant|sessant|settant|ottant|novant|uno|un|la|a|i|o|e)+"
)


def parole_da_registrare(body: str, pronunce: dict[str, str]) -> list[str]:
    """Parole straniere e sigle dello script senza pronuncia registrata (bloccano la produzione).

    Una parola è "straniera" se in inglese è più usata che in italiano, o se in italiano è sconosciuta
    (dati di frequenza di wordfreq). Il confronto non dipende dalla grafia: trova anche "compliance" o "data".
    """
    from wordfreq import zipf_frequency  # noqa: E402

    testo = apply_pronunce(body, {k: " " for k in pronunce})  # toglie le parti già registrate
    trovate: dict[str, int] = {}
    for parola in re.findall(r"[^\W\d_]+(?!['’\w])", testo):
        w = parola.lower()
        if len(w) < 2 or w in LETTE_BENE or NUMERO_RE.fullmatch(w):
            continue
        it, en = zipf_frequency(w, "it"), zipf_frequency(w, "en")
        sigla = parola.isupper()
        straniera = it < 5.5 and en > it - 0.3 and not (en == 0 and it > 0)
        if sigla or straniera:
            trovate[parola] = trovate.get(parola, 0) + 1
    return sorted(trovate, key=lambda x: (-trovate[x], x.lower()))


# Parole italiane, o straniere che la voce italiana legge già bene: non vanno registrate.
LETTE_BENE = set("""
    agenda agentica agentico agentiche agentici antitrust audio camera data decide false idea indiana iran media
    menu multimodali note partner pre produce sale zero test team top ticket yoga clip flash gemini google
    hosting input kernel kimi live microsoft mistral nadella nano pro standby duplex amazon astra
    backend bench default front end export android gigabyte ottimizzatori conversazionali app web blog post sport
    ha ho hai hanno ce ne me te se re su va fa sta da di in con per
""".split())


def split_sentences(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"(?<=[.!?])\s+", text.strip()) if p.strip()]


def chunk_body(body: str) -> list[list[str]]:
    """Paragrafi -> sotto-chunk sotto MAX_CHUNK_CHARS (come nel podcast on demand)."""
    paragraphs: list[list[str]] = []
    for para in (p.strip() for p in re.split(r"\n\s*\n", body)):
        if not para:
            continue
        para = " ".join(para.split())
        if len(para) <= MAX_CHUNK_CHARS:
            paragraphs.append([para])
            continue
        sub: list[str] = []
        buf = ""
        for sent in split_sentences(para):
            candidate = f"{buf} {sent}".strip()
            if buf and len(candidate) > MAX_CHUNK_CHARS:
                sub.append(buf)
                buf = sent
            else:
                buf = candidate
        if buf:
            sub.append(buf)
        paragraphs.append(sub or [para])
    return paragraphs


def verifica(ep_dir: Path, config: dict[str, Any]) -> tuple[dict[str, Any], str, dict[str, Any], str]:
    """Controlli deterministici. Solleva ErroreVerifica con tutti i problemi trovati."""
    problemi: list[str] = []
    data = ep_dir.name
    if not DATA_RE.match(data):
        raise ErroreVerifica(f"La cartella deve chiamarsi AAAA-MM-GG, trovato: {data}")

    for nome in ("script.md", "shownotes.md", "notizie.yaml", "brief.md"):
        if not (ep_dir / nome).is_file():
            problemi.append(f"manca {nome}")
    if problemi:
        raise ErroreVerifica("; ".join(problemi))

    post = frontmatter.load(str(ep_dir / "script.md"))
    meta, body = dict(post.metadata), post.content
    for campo in ("titolo", "descrizione", "data"):
        if not str(meta.get(campo, "")).strip():
            problemi.append(f"front-matter: campo '{campo}' mancante")
    if str(meta.get("data", "")) != data:
        problemi.append(f"front-matter: data '{meta.get('data')}' diversa dalla cartella '{data}'")

    ep_cfg = config.get("episodio", {})
    n_parole = len(re.findall(r"\w+", body))
    pmin, pmax = int(ep_cfg.get("parole_min", 750)), int(ep_cfg.get("parole_max", 2800))
    if not pmin <= n_parole <= pmax:
        problemi.append(f"corpo di {n_parole} parole: deve stare tra {pmin} e {pmax} (5-20 minuti)")

    for i, riga in enumerate(body.splitlines(), 1):
        s = riga.strip()
        if s.startswith(("#", "- ", "* ", "> ", "```")) or re.match(r"^\d+\.\s", s) or "**" in s:
            problemi.append(f"riga {i}: markdown nel corpo ({s[:40]!r}); il corpo deve essere testo piano")
        if re.search(r"https?://", s):
            problemi.append(f"riga {i}: URL nel corpo; gli URL vanno nelle show notes")

    notizie = load_yaml(ep_dir / "notizie.yaml")
    for campo in ("periodo_dal", "periodo_al", "approfondimenti", "rassegna"):
        if campo not in notizie:
            problemi.append(f"notizie.yaml: campo '{campo}' mancante")
    n_appr = len(notizie.get("approfondimenti") or [])
    if n_appr > int(ep_cfg.get("max_approfondimenti", 3)):
        problemi.append(f"notizie.yaml: {n_appr} approfondimenti, massimo {ep_cfg.get('max_approfondimenti', 3)}")

    shownotes = (ep_dir / "shownotes.md").read_text(encoding="utf-8")
    if not re.search(r"https?://", shownotes):
        problemi.append("shownotes.md senza link alle fonti")

    pron_ep = ep_dir / "pronunce.yaml"
    if pron_ep.exists():
        try:
            dati = load_yaml(pron_ep)
            if not isinstance(dati, dict) or not all(isinstance(v, str) for v in dati.values()):
                problemi.append("pronunce.yaml della puntata: deve essere un elenco \"parola\": \"come si legge\"")
        except yaml.YAMLError as e:
            problemi.append(f"pronunce.yaml della puntata non valido: {e}")

    if not any(p.startswith("pronunce.yaml") for p in problemi):
        mancanti = parole_da_registrare(body, carica_pronunce(ep_dir))
        if mancanti:
            problemi.append(
                f"{len(mancanti)} parole senza pronuncia registrata: {', '.join(mancanti)}. "
                f"Registrale TUTTE in puntate/{data}/pronunce.yaml (passo 5 di PROCEDURA.md)")

    if problemi:
        raise ErroreVerifica("\n  - " + "\n  - ".join(problemi))

    logger.info("Verifica superata: %d parole (~%.0f min), %d approfondimenti",
                n_parole, n_parole / 142, n_appr)
    return meta, body, notizie, shownotes


def aggiorna_storico(config: dict[str, Any], data: str, titolo: str, notizie: dict[str, Any]) -> None:
    path = ROOT / "storico.yaml"
    storico = load_yaml(path)
    puntate = [p for p in (storico.get("puntate") or []) if str(p.get("data")) != data]
    puntate.append({
        "data": data,
        "titolo": titolo,
        "periodo_dal": str(notizie.get("periodo_dal", "")),
        "periodo_al": str(notizie.get("periodo_al", "")),
        "approfondimenti": notizie.get("approfondimenti") or [],
        "rassegna": notizie.get("rassegna") or [],
    })
    puntate.sort(key=lambda p: str(p.get("data")))
    puntate = puntate[-int(config.get("feed", {}).get("storico_max_puntate", 60)):]
    ultima = puntate[-1]
    out = {
        "ultima_puntata": {"data": ultima["data"], "periodo_al": ultima["periodo_al"]},
        "puntate": puntate,
    }
    with path.open("w", encoding="utf-8") as f:
        f.write("# Aggiornato da pipeline/produce.py: non modificare a mano.\n")
        yaml.safe_dump(out, f, allow_unicode=True, sort_keys=False, width=110)
    logger.info("storico.yaml aggiornato (ultima puntata: %s)", data)


_motore: Any = None


def _avvia_motore(config: dict[str, Any], n_processi: int) -> None:
    global _motore
    from tts import get_engine  # noqa: E402

    if n_processi > 1:
        import torch

        torch.set_num_threads(1)
    _motore = get_engine(config)


def _sintetizza(lavoro: tuple[str, str]) -> None:
    testo, out = lavoro
    tmp = Path(out).with_suffix(".tmp.wav")  # rinominato solo a fine scrittura: niente pezzi a metà nella cache
    _motore.synthesize(testo, tmp)
    tmp.replace(out)


def sintetizza_tutto(lavori: list[tuple[str, str]], config: dict[str, Any]) -> None:
    """Genera i chunk mancanti, su più processi se tts.processi > 1."""
    n = min(int(config.get("tts", {}).get("processi", 1)), len(lavori))
    if not lavori:
        return
    if n <= 1:
        _avvia_motore(config, 1)
        for i, lavoro in enumerate(lavori, 1):
            _sintetizza(lavoro)
            if i % 20 == 0 or i == len(lavori):
                logger.info("TTS: %d/%d chunk", i, len(lavori))
        return
    import multiprocessing as mp

    with mp.get_context("spawn").Pool(n, _avvia_motore, (config, n)) as pool:
        for i, _ in enumerate(pool.imap_unordered(_sintetizza, lavori), 1):
            if i % 20 == 0 or i == len(lavori):
                logger.info("TTS: %d/%d chunk", i, len(lavori))


def main(argv: list[str]) -> int:
    args = [a for a in argv if not a.startswith("--")]
    solo_verifica = "--verifica" in argv
    if len(args) != 1:
        logger.error("Uso: python pipeline/produce.py puntate/AAAA-MM-GG [--verifica]")
        return 2
    ep_dir = Path(args[0])
    ep_dir = ep_dir if ep_dir.is_absolute() else (ROOT / ep_dir)
    ep_dir = ep_dir.resolve()
    if not ep_dir.is_dir():
        logger.error("Cartella puntata non trovata: %s", ep_dir)
        return 2

    config = load_yaml(ROOT / "config.yaml")
    try:
        meta, body, notizie, shownotes = verifica(ep_dir, config)
    except ErroreVerifica as exc:
        logger.error("Verifica NON superata: %s", exc)
        return 1
    if solo_verifica:
        return 0

    from assemble import assemble_episode  # noqa: E402  (import pesanti solo qui)
    from feed import generate_feed, shownotes_to_html, upsert_episode  # noqa: E402

    data = ep_dir.name
    pod = config.get("podcast", {})
    titolo = str(meta["titolo"])
    pronunce = carica_pronunce(ep_dir)
    paragraphs = chunk_body(apply_pronunce(body, pronunce))
    logger.info("Puntata '%s': %d paragrafi, %d chunk", titolo, len(paragraphs),
                sum(len(p) for p in paragraphs))

    cache_dir = ep_dir / ".tts_cache"
    cache_dir.mkdir(parents=True, exist_ok=True)
    wav_paragraphs: list[list[Path]] = []
    lavori: list[tuple[str, str]] = []
    for pi, sub_chunks in enumerate(paragraphs):
        wavs = []
        for si, text in enumerate(sub_chunks):
            out = cache_dir / f"par{pi:03d}_sub{si:02d}.wav"
            if not (out.exists() and out.stat().st_size > 0):
                lavori.append((text, str(out)))
            wavs.append(out)
        wav_paragraphs.append(wavs)
    sintetizza_tutto(lavori, config)

    nome_file = f"{pod.get('prefisso_file', 'il-punto-ai')}-{data}.mp3"
    out_mp3 = DOCS / "episodes" / nome_file
    assemble_episode(wav_paragraphs, out_mp3, config, {
        "titolo": titolo,
        "album": pod.get("titolo", ""),
        "artista": pod.get("autore", ""),
        "anno": data[:4],
        "descrizione": str(meta.get("descrizione", "")),
    })

    from pydub import AudioSegment
    durata_sec = len(AudioSegment.from_file(str(out_mp3))) / 1000.0
    dimensione = out_mp3.stat().st_size
    if durata_sec > 21 * 60:
        logger.warning("Durata %.1f min oltre i 20 minuti previsti", durata_sec / 60)

    upsert_episode(DOCS, {
        "guid": f"{pod.get('prefisso_file', 'il-punto-ai')}-{data}",
        "titolo": titolo,
        "descrizione": str(meta.get("descrizione", "")),
        "data": data,
        "pubblicato": datetime.now(timezone.utc).replace(microsecond=0).isoformat(),
        "durata": round(durata_sec, 1),
        "dimensione": dimensione,
        "file": nome_file,
        "shownotes_html": shownotes_to_html(shownotes),
    }, retention=int(config.get("feed", {}).get("retention_episodi", 30)))
    generate_feed(config, DOCS)
    aggiorna_storico(config, data, titolo, notizie)

    logger.info("=== FATTO === %s  durata %.1f min  %.1f MB", out_mp3.relative_to(ROOT),
                durata_sec / 60, dimensione / (1024 * 1024))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main(sys.argv[1:]))
    except KeyboardInterrupt:
        logger.warning("Interrotto: i chunk già generati restano in .tts_cache, ri-esegui per riprendere.")
        raise SystemExit(130)

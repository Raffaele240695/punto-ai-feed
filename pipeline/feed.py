"""Feed RSS del podcast "Il punto sull'AI". Deterministico, senza LLM.

Derivato da Podcast/pipeline/feed.py. Differenze:
- feed ed episodi vivono in docs/ (radice di GitHub Pages);
- pubDate = istante reale di pubblicazione (campo `pubblicato`, ISO 8601 UTC);
- retention: restano solo gli ultimi N episodi, gli mp3 più vecchi vengono rimossi;
- le show notes (fonti con link) finiscono nel feed come content:encoded.
"""
from __future__ import annotations

import html
import logging
import re
from datetime import datetime, timezone
from email.utils import format_datetime
from pathlib import Path
from typing import Any
from xml.sax.saxutils import escape

import yaml

logger = logging.getLogger(__name__)

ITUNES_NS = "http://www.itunes.com/dtds/podcast-1.0.dtd"
CONTENT_NS = "http://purl.org/rss/1.0/modules/content/"


def load_episodes(docs: Path) -> list[dict[str, Any]]:
    path = docs / "episodes.yaml"
    if not path.exists():
        return []
    with path.open(encoding="utf-8") as f:
        data = yaml.safe_load(f) or {}
    return list(data.get("episodi", []))


def save_episodes(docs: Path, episodi: list[dict[str, Any]]) -> None:
    path = docs / "episodes.yaml"
    with path.open("w", encoding="utf-8") as f:
        yaml.safe_dump({"episodi": episodi}, f, allow_unicode=True, sort_keys=False)


def upsert_episode(docs: Path, meta: dict[str, Any], retention: int) -> list[str]:
    """Inserisce/aggiorna l'episodio (per guid), applica la retention e
    cancella gli mp3 usciti dal feed. Ritorna i file rimossi."""
    esistenti = load_episodes(docs)
    for e in esistenti:  # puntata rigenerata: conserva la data di pubblicazione originale
        if e.get("guid") == meta["guid"] and e.get("pubblicato"):
            meta = {**meta, "pubblicato": e["pubblicato"]}
    episodi = [e for e in esistenti if e.get("guid") != meta["guid"]]
    episodi.append(meta)
    episodi.sort(key=lambda e: str(e.get("pubblicato", e.get("data", ""))))
    rimossi: list[str] = []
    if retention > 0 and len(episodi) > retention:
        vecchi, episodi = episodi[:-retention], episodi[-retention:]
        for e in vecchi:
            mp3 = docs / "episodes" / str(e.get("file", ""))
            if mp3.is_file():
                mp3.unlink()
                rimossi.append(mp3.name)
    save_episodes(docs, episodi)
    for nome in rimossi:
        logger.info("Retention: rimosso %s", nome)
    return rimossi


def _fmt_duration(seconds: float) -> str:
    total = int(round(seconds))
    h, rem = divmod(total, 3600)
    m, s = divmod(rem, 60)
    return f"{h:02d}:{m:02d}:{s:02d}"


def _pubdate(ep: dict[str, Any]) -> str:
    raw = str(ep.get("pubblicato", ""))
    try:
        dt = datetime.fromisoformat(raw.replace("Z", "+00:00"))
    except ValueError:
        try:
            dt = datetime.strptime(str(ep.get("data", "")), "%Y-%m-%d").replace(hour=5)
        except ValueError:
            dt = datetime.now(timezone.utc)
    if dt.tzinfo is None:
        dt = dt.replace(tzinfo=timezone.utc)
    return format_datetime(dt)


_LINK = re.compile(r"\[([^\]]+)\]\((https?://[^)\s]+)\)")
_BOLD = re.compile(r"\*\*([^*]+)\*\*")


def shownotes_to_html(md: str) -> str:
    """Conversione minima markdown -> HTML per le show notes nel feed:
    titoli, elenchi puntati, link, grassetto, paragrafi."""
    out: list[str] = []
    in_list = False
    for raw in md.splitlines():
        line = raw.strip()
        if not line:
            if in_list:
                out.append("</ul>")
                in_list = False
            continue
        is_item = line.startswith(("- ", "* "))
        if in_list and not is_item:
            out.append("</ul>")
            in_list = False
        text = html.escape(line.lstrip("#-* ").strip(), quote=False)
        text = _LINK.sub(lambda m: f'<a href="{m.group(2)}">{m.group(1)}</a>', text)
        text = _BOLD.sub(r"<b>\1</b>", text)
        if line.startswith("#"):
            if line.startswith("# "):
                continue  # il titolo della puntata è già nel feed
            out.append(f"<h3>{text}</h3>")
        elif is_item:
            if not in_list:
                out.append("<ul>")
                in_list = True
            out.append(f"<li>{text}</li>")
        else:
            out.append(f"<p>{text}</p>")
    if in_list:
        out.append("</ul>")
    return "".join(out)


def generate_feed(config: dict[str, Any], docs: Path) -> Path:
    pod = config.get("podcast", {})
    base_url = str(pod.get("base_url", "")).rstrip("/")
    titolo = pod.get("titolo", "Podcast")
    autore = pod.get("autore", "")
    descrizione = str(pod.get("descrizione", "")).strip()
    cover_url = f"{base_url}/cover.jpg"

    episodi = sorted(load_episodes(docs),
                     key=lambda e: str(e.get("pubblicato", e.get("data", ""))), reverse=True)

    items: list[str] = []
    for ep in episodi:
        enclosure_url = f"{base_url}/episodes/{ep['file']}"
        note_html = str(ep.get("shownotes_html", ""))
        content = (f"\n      <content:encoded><![CDATA[{note_html.replace(']]>', ']]&gt;')}]]></content:encoded>"
                   if note_html else "")
        items.append(f"""    <item>
      <title>{escape(str(ep.get('titolo', '')))}</title>
      <description>{escape(str(ep.get('descrizione', '')))}</description>
      <itunes:summary>{escape(str(ep.get('descrizione', '')))}</itunes:summary>{content}
      <enclosure url="{escape(enclosure_url)}" length="{int(ep.get('dimensione', 0))}" type="audio/mpeg"/>
      <guid isPermaLink="false">{escape(str(ep.get('guid', '')))}</guid>
      <pubDate>{_pubdate(ep)}</pubDate>
      <itunes:duration>{_fmt_duration(float(ep.get('durata', 0)))}</itunes:duration>
      <itunes:explicit>false</itunes:explicit>
    </item>""")

    feed = f"""<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="{ITUNES_NS}" xmlns:content="{CONTENT_NS}">
  <channel>
    <title>{escape(str(titolo))}</title>
    <description>{escape(descrizione)}</description>
    <link>{escape(base_url)}</link>
    <language>it</language>
    <itunes:author>{escape(str(autore))}</itunes:author>
    <itunes:summary>{escape(descrizione)}</itunes:summary>
    <itunes:owner>
      <itunes:name>{escape(str(autore))}</itunes:name>
    </itunes:owner>
    <itunes:image href="{escape(cover_url)}"/>
    <itunes:category text="Technology"/>
    <itunes:explicit>false</itunes:explicit>
    <itunes:type>episodic</itunes:type>
{chr(10).join(items)}
  </channel>
</rss>
"""
    out = docs / "feed.xml"
    out.write_text(feed, encoding="utf-8")
    logger.info("feed.xml aggiornato (%d episodi)", len(episodi))
    return out

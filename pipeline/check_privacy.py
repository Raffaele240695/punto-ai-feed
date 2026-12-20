"""Controllo anonimato prima della pubblicazione. Deterministico, solo libreria standard.

Uso:
    python pipeline/check_privacy.py                    # prima del commit/push (agente)
    python pipeline/check_privacy.py --range A..B       # in GitHub Actions, sui commit in arrivo

Blocca (exit 1):
- indirizzi email nei file di testo del repo, salvo quelli "noreply";
- commit con autore/committer fuori dalle identità neutre ammesse o con email non "noreply";
- in modalità locale, un'identità git configurata non neutra.

Il controllo NON contiene dati personali dell'utente (il repo è pubblico): usa una
lista di identità ammesse invece di una lista di nomi vietati.
"""
from __future__ import annotations

import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
NOMI_AMMESSI = {"Note di AI", "Claude", "github-actions[bot]", "GitHub"}
ESTENSIONI_TESTO = {".md", ".yaml", ".yml", ".xml", ".html", ".py", ".txt", ".json", ".sh", ".toml", ""}
EMAIL_RE = re.compile(r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}")


def git(*args: str) -> str:
    return subprocess.run(["git", *args], cwd=ROOT, capture_output=True, text=True, check=False).stdout


def email_ammessa(addr: str) -> bool:
    return "noreply" in addr.lower()


def controlla_file() -> list[str]:
    problemi = []
    nomi = set(git("ls-files").splitlines()) | set(git("ls-files", "-o", "--exclude-standard").splitlines())
    for nome in sorted(nomi):
        p = ROOT / nome
        if not p.is_file() or p.suffix.lower() not in ESTENSIONI_TESTO or nome.startswith(".git/"):
            continue
        try:
            testo = p.read_text(encoding="utf-8")
        except (UnicodeDecodeError, OSError):
            continue
        for n_riga, riga in enumerate(testo.splitlines(), 1):
            for addr in EMAIL_RE.findall(riga):
                if not email_ammessa(addr):
                    problemi.append(f"{nome}:{n_riga}: indirizzo email '{addr}'")
    return problemi


def controlla_commit(rng: str) -> list[str]:
    problemi = []
    log = git("log", "--format=%H%x1f%an%x1f%ae%x1f%cn%x1f%ce%x1f%B%x1e", rng)
    for rec in filter(None, (r.strip() for r in log.split("\x1e"))):
        sha, an, ae, cn, ce, msg = (rec.split("\x1f") + [""] * 6)[:6]
        for ruolo, nome, email in (("autore", an, ae), ("committer", cn, ce)):
            if nome not in NOMI_AMMESSI or not email_ammessa(email):
                problemi.append(f"commit {sha[:8]}: {ruolo} non neutro (nome o email fuori dalle identità ammesse)")
        for addr in EMAIL_RE.findall(msg):
            if not email_ammessa(addr):
                problemi.append(f"commit {sha[:8]}: email nel messaggio di commit")
    return problemi


def controlla_identita_locale() -> list[str]:
    nome = git("config", "user.name").strip()
    email = git("config", "user.email").strip()
    if nome not in NOMI_AMMESSI or not email_ammessa(email):
        return ["identità git locale non neutra: imposta quella indicata in PROCEDURA.md (passo 0)"]
    return []


def main(argv: list[str]) -> int:
    rng = None
    if "--range" in argv:
        rng = argv[argv.index("--range") + 1]
    problemi = controlla_file()
    if rng:
        problemi += controlla_commit(rng)
    else:
        problemi += controlla_identita_locale()
        if git("rev-parse", "--verify", "--quiet", "origin/main").strip():
            problemi += controlla_commit("origin/main..HEAD")
    if problemi:
        print("CONTROLLO ANONIMATO NON SUPERATO:")
        for p in problemi:
            print(f"  - {p}")
        return 1
    print("Controllo anonimato superato.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))

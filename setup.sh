#!/usr/bin/env bash
# Installazione dell'ambiente nella macchina cloud (Linux).
#   bash setup.sh base   -> virtualenv + PyYAML (pochi secondi): basta per raccogli_feed.py e i controlli
#   bash setup.sh tts    -> espeak-ng, ffmpeg, torch CPU, kokoro e dipendenze (qualche minuto)
#   bash setup.sh        -> entrambe
# Idempotente: si può rilanciare. Log in .setup-<fase>.log, esito in .setup-<fase>.ok / .setup-<fase>.err
set -uo pipefail
cd "$(dirname "$0")"
FASE="${1:-tutto}"
TORCH_VERSION="2.12.1"
# Download classico da Hugging Face (huggingface.co + CDN), senza il protocollo Xet
# che usa host aggiuntivi non presenti tra i domini consentiti dell'ambiente cloud.
export HF_HUB_DISABLE_XET=1

scegli_python() {
  for p in python3.12 python3.13 python3.11 python3; do
    if command -v "$p" >/dev/null 2>&1 && "$p" -c 'import sys; sys.exit(0 if sys.version_info >= (3, 11) else 1)'; then
      echo "$p"; return 0
    fi
  done
  return 1
}

fase_base() {
  if [ ! -x .venv/bin/python ]; then
    if PY=$(scegli_python); then
      "$PY" -m venv .venv
    elif command -v uv >/dev/null 2>&1; then
      uv venv --python 3.12 .venv && uv pip install --python .venv/bin/python pip
    else
      echo "Serve Python >= 3.11 (Kokoro non supporta versioni precedenti)"; return 1
    fi
  fi
  .venv/bin/python -m pip install -q --upgrade pip
  .venv/bin/python -m pip install -q "PyYAML==6.0.3" "python-frontmatter==1.3.0" "wordfreq==3.1.1"
}

fase_tts() {
  SUDO=""
  if [ "$(id -u)" -ne 0 ] && command -v sudo >/dev/null 2>&1; then SUDO="sudo"; fi
  if ! command -v espeak-ng >/dev/null 2>&1 || ! command -v ffmpeg >/dev/null 2>&1; then
    $SUDO apt-get update -qq && $SUDO apt-get install -y -qq espeak-ng ffmpeg || return 1
  fi
  .venv/bin/python -m pip install -q "torch==${TORCH_VERSION}" --index-url https://download.pytorch.org/whl/cpu || return 1
  .venv/bin/python -m pip install -q -r requirements.txt || return 1
  # Scarica modello e voce e verifica che la sintesi italiana funzioni davvero.
  .venv/bin/python - <<'PY' || return 1
import sys
sys.path.insert(0, "pipeline")
from pathlib import Path
import yaml
from tts import get_engine
cfg = yaml.safe_load(open("config.yaml", encoding="utf-8"))
get_engine(cfg).synthesize("Prova della voce.", Path("/tmp/prova-voce.wav"))
print("Sintesi di prova riuscita")
PY
}

esegui() {
  local f="$1"
  rm -f ".setup-$f.ok" ".setup-$f.err"
  if "fase_$f" > ".setup-$f.log" 2>&1; then
    touch ".setup-$f.ok"; echo "setup $f: OK"
  else
    touch ".setup-$f.err"; echo "setup $f: ERRORE (vedi .setup-$f.log)"; tail -20 ".setup-$f.log"; return 1
  fi
}

case "$FASE" in
  base) esegui base ;;
  tts) esegui tts ;;
  tutto) esegui base && esegui tts ;;
  *) echo "Uso: bash setup.sh [base|tts]"; exit 2 ;;
esac

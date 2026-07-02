#!/usr/bin/env bash
set -euo pipefail

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT"

python -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"

if [[ ! -f config/config.yaml ]]; then
  cp config/config.example.yaml config/config.yaml
  echo "Created config/config.yaml from example."
fi

echo "Bootstrap complete. Activate with: source .venv/bin/activate"

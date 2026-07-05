#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"
if [ ! -f .env ]; then
  echo "No .env found. Copying .env.example → .env. Edit it with your tokens, then re-run."
  cp .env.example .env
  exit 1
fi
python3 bot.py

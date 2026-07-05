@echo off
cd /d "%~dp0"
if not exist .env (
  echo No .env found. Copying .env.example -^> .env. Edit it with your tokens, then re-run.
  copy .env.example .env
  exit /b 1
)
python bot.py

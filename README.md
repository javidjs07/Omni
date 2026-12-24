# Lucifin Lancelot — Omniheroes Mentor Bot

**Project page:** https://javidjs07.github.io/Omni/

**Keywords:** discord bot, python, gemini api, rag, retrieval augmented generation, chatbot, game bot, omniheroes


**Guardian of the Codex — a Discord mentor bot for Omniheroes with 15 years of hard-earned wisdom.**

One command. Ask anything. Get a real mentor answer.

```
Qs/ What's the best F2P team for the first two weeks?
Qs/ Should I pull on Oath or wait for the rebate?
Qs/ Rate Pandora vs Hela for Rift Odyssey
```

---

## What you get

- **One command:** `Qs/<your question>` — free-form English, no keywords required.
- **RAG-powered mentor:** every answer is grounded in the Guardian's Codex knowledge base (heroes, F2P playbook, spender guide, rune priorities, weekly spending plans, synergies) plus the [omniheroes.netlify.app](https://omniheroes.netlify.app/) reference.
- **100% free brain:** uses Google's **Gemini 2.0 Flash** free tier (1500 requests/day free — you just need a free API key from [aistudio.google.com](https://aistudio.google.com/app/apikey)).
- **Clean architecture:** bot logic, retrieval, persona, and knowledge are cleanly separated. Data lives in `knowledge/*.json` — you can edit or extend without touching a single line of Python.
- **Dragon avatar included:** `assets/lucifin_avatar.png` — set it in the Discord Developer Portal.

---

## Quick start (5 minutes)

### 1. Requirements
- Python **3.10+**
- A Discord bot token — [create one here](https://discord.com/developers/applications) → New Application → Bot → Reset Token → copy. Enable **MESSAGE CONTENT INTENT** in the Bot page.
- A free Gemini API key — [get one here](https://aistudio.google.com/app/apikey).

### 2. Install
```bash
cd lucifin_lancelot
pip install -r requirements.txt
```

### 3. Configure
Copy `.env.example` to `.env`, then fill in:
```
DISCORD_TOKEN=your_discord_bot_token
GEMINI_API_KEY=your_gemini_free_key
GEMINI_MODEL=gemini-2.0-flash    # free, fast
COMMAND_PREFIX=Qs/
```

### 4. Run
Linux/Mac:
```bash
bash run.sh
```
Windows:
```
run.bat
```

You'll see `[Lucifin Lancelot] online as YourBotName#1234`. Invite the bot to your server (Discord Developer Portal → OAuth2 → URL Generator → scopes: `bot`, permissions: **Send Messages, Read Message History, Embed Links**).

### 5. Set the avatar
Discord Developer Portal → your app → General Information → upload `assets/lucifin_avatar.png` as the app icon. Rename the bot to **Lucifin Lancelot**.

---

## Architecture

```
lucifin_lancelot/
├── bot.py                    # Discord entrypoint (discord.py)
├── config.py                 # env + settings loader
├── mentor/
│   ├── __init__.py
│   ├── gemini_client.py      # thin async wrapper around Gemini free API
│   ├── retriever.py          # BM25-style keyword retrieval over corpus.json
│   ├── persona.py            # the 15-year veteran mentor system prompt
│   └── formatter.py          # Discord embed + markdown formatting
├── knowledge/
│   ├── meta.json             # game facts + glossary
│   ├── sections.json         # full sections (Beginner, F2P, Spender, Endgame, Gear, etc.)
│   ├── beginner_steps.json   # 10-step roadmap
│   ├── heroes.json           # 94 hero entries (name, stars, notes, context)
│   ├── gear_and_spending.json
│   ├── synergies.json
│   ├── callouts.json         # official tips/warnings
│   ├── spending_weeks.json   # 8-week paid spending plan
│   └── corpus.json           # unified retrieval corpus (202 chunks)
├── assets/
│   └── lucifin_avatar.png    # dragon avatar
├── requirements.txt
├── .env.example
├── run.sh / run.bat
└── README.md
```

### How answers are generated

1. User sends `Qs/ how do I play Astrid?`
2. `retriever.py` scores every corpus chunk against the question using a lightweight keyword/BM25 hybrid → returns top 8 most relevant passages.
3. `persona.py` wraps them + the mentor persona into a Gemini prompt.
4. `gemini_client.py` calls Gemini free API, returns a mentor-style answer.
5. `formatter.py` renders it into a Discord embed (dragon avatar, gold accent, Cinzel-vibe).

### Extend / update knowledge

- Add a new tip: append to `knowledge/callouts.json`.
- Add a new hero: append an entry to `knowledge/heroes.json`.
- **After any edit**, rebuild the retrieval corpus:
  ```bash
  python -m mentor.rebuild_corpus
  ```
  (or just restart the bot — it re-indexes on startup.)

---

## Command reference

| Command | What it does |
|---|---|
| `Qs/ <question>` | Ask the mentor anything about Omniheroes |
| `Qs/help` | Show what Lucifin can do |
| `Qs/about` | Bot info + credits |

The bot only responds to `Qs/` messages — it never interrupts normal chat.

---

## Credits

Knowledge base sourced from the community Guardian's Codex maintained by **Azu (Azuhilies)**, **TungDungiini**, and the Omniheroes Discord community. Hero art, names, and game data © OmniDream Games. This bot is unofficial and fan-made.

Persona: **Lucifin Lancelot, Guardian of the Codex.** Ink is myth. Memory is power. The Codex endures.

"""Lucifin Lancelot — Discord entrypoint."""
import logging
import discord

import config
from mentor.retriever import Retriever
from mentor.gemini_client import GeminiClient
from mentor.persona import build_prompt
from mentor.formatter import mentor_embed, help_embed, about_embed

logging.basicConfig(
    level=logging.INFO,
    format="[%(asctime)s] %(levelname)s %(name)s: %(message)s",
    datefmt="%H:%M:%S",
)
log = logging.getLogger("lucifin")


def main() -> None:
    missing = config.validate()
    if missing:
        log.error("Missing required env vars: %s — edit .env and try again.", ", ".join(missing))
        raise SystemExit(1)

    log.info("Loading knowledge corpus…")
    retriever = Retriever(config.KNOWLEDGE_DIR / "corpus.json")
    log.info("Corpus loaded: %d chunks.", len(retriever.corpus))

    gemini = GeminiClient(config.GEMINI_API_KEY, config.GEMINI_MODEL)
    log.info("Gemini client ready (model=%s).", config.GEMINI_MODEL)

    intents = discord.Intents.default()
    intents.message_content = True
    client = discord.Client(intents=intents)

    prefix = config.COMMAND_PREFIX

    @client.event
    async def on_ready():
        log.info("[%s] online as %s (id=%s)", config.BOT_NAME, client.user, client.user.id)
        try:
            await client.change_presence(
                activity=discord.Activity(
                    type=discord.ActivityType.watching,
                    name=f"Guardians • {prefix} to ask",
                )
            )
        except Exception:
            pass

    @client.event
    async def on_message(message: discord.Message):
        if message.author.bot or not message.content:
            return
        content = message.content.strip()
        if not content.lower().startswith(prefix.lower()):
            return

        payload = content[len(prefix):].strip()

        # help / about aliases
        if payload.lower() in ("help", "?", ""):
            await message.reply(embed=help_embed(prefix), mention_author=False)
            return
        if payload.lower() in ("about", "credits"):
            await message.reply(embed=about_embed(), mention_author=False)
            return

        question = payload
        log.info("Q from %s: %s", message.author, question[:120])

        async with message.channel.typing():
            passages = retriever.search(question, k=8)
            if not passages:
                answer = (
                    "The Codex holds no whisper of that yet, Guardian. 🐉\n"
                    "Try rephrasing — mention a hero, mode, or system by name "
                    "(e.g. *Rift Odyssey*, *Oracle Rebate*, *Pandora*, *runes*)."
                )
                await message.reply(embed=mentor_embed(question, answer, []), mention_author=False)
                return

            prompt = build_prompt(question, passages)
            answer = await gemini.generate(prompt)
            sources = [p["source"] for p in passages]

        await message.reply(embed=mentor_embed(question, answer, sources), mention_author=False)

    client.run(config.DISCORD_TOKEN, log_handler=None)


if __name__ == "__main__":
    main()

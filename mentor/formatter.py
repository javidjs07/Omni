"""Discord embed formatting for Lucifin Lancelot."""
import discord
from config import BOT_NAME, BOT_FOOTER, BRAND_COLOR

def mentor_embed(question: str, answer: str, sources: list[str]) -> discord.Embed:
    # Trim to Discord safety limits
    if len(answer) > 4000:
        answer = answer[:3990] + "…"
    e = discord.Embed(
        description=answer,
        color=BRAND_COLOR,
    )
    q = question if len(question) <= 240 else question[:237] + "…"
    e.set_author(name=f"🐉 {BOT_NAME}")
    e.add_field(name="📜 The Guardian asked", value=f"> {q}", inline=False)
    if sources:
        src = ", ".join(sorted(set(sources))[:6])
        e.set_footer(text=f"{BOT_FOOTER}  •  Sources: {src}")
    else:
        e.set_footer(text=BOT_FOOTER)
    return e

def help_embed(prefix: str) -> discord.Embed:
    e = discord.Embed(
        title=f"🐉 {BOT_NAME}",
        description=(
            f"I am Lucifin Lancelot, Guardian of the Codex — mentor to every Omniguardian "
            f"who walks this hall. Ask me anything about Omniheroes.\n\n"
            f"**One command, no keywords needed:**\n"
            f"`{prefix} <your question in plain English>`\n\n"
            f"**Examples**\n"
            f"• `{prefix} What's the best F2P team in the first 2 weeks?`\n"
            f"• `{prefix} Should I ascend Pandora or Hela first?`\n"
            f"• `{prefix} Explain the rune cycling trick in Sanctuary of Eve`\n"
            f"• `{prefix} How does the Oath Recall work for a whale?`\n\n"
            f"**Utility**\n"
            f"• `{prefix}help` — this message\n"
            f"• `{prefix}about` — credits & sources"
        ),
        color=BRAND_COLOR,
    )
    e.set_footer(text=BOT_FOOTER)
    return e

def about_embed() -> discord.Embed:
    e = discord.Embed(
        title=f"🐉 {BOT_NAME}",
        description=(
            "Fifteen years of Omniheroes wisdom, distilled into scales and ink.\n\n"
            "**Knowledge base:** the community Guardian's Codex maintained by "
            "**Azu (Azuhilies)**, **TungDungiini**, and the Omniheroes Discord.\n"
            "**Live reference:** https://omniheroes.netlify.app/\n\n"
            "Hero art, names, and game data © OmniDream Games. This bot is unofficial and fan-made."
        ),
        color=BRAND_COLOR,
    )
    e.set_footer(text=BOT_FOOTER)
    return e

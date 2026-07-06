"""Multi-provider free AI client (OpenAI-compatible chat completions).

Tries providers in order until one has a key configured. All of these
have generous free tiers — no credit card needed:

  1. Groq          — https://console.groq.com/keys   (llama-3.3-70b, VERY fast)
  2. OpenRouter    — https://openrouter.ai/keys      (many free models)
  3. Cerebras      — https://cloud.cerebras.ai       (llama-3.3-70b, fastest)
  4. Gemini        — https://aistudio.google.com/apikey  (legacy fallback)
"""
import asyncio
import aiohttp

PROVIDERS = [
    {
        "name": "groq",
        "env": "GROQ_API_KEY",
        "url": "https://api.groq.com/openai/v1/chat/completions",
        "model": "llama-3.3-70b-versatile",
    },
    {
        "name": "cerebras",
        "env": "CEREBRAS_API_KEY",
        "url": "https://api.cerebras.ai/v1/chat/completions",
        "model": "llama-3.3-70b",
    },
    {
        "name": "openrouter",
        "env": "OPENROUTER_API_KEY",
        "url": "https://openrouter.ai/api/v1/chat/completions",
        "model": "meta-llama/llama-3.3-70b-instruct:free",
    },
]


class AIClient:
    def __init__(self, api_key: str, provider: dict, model_override: str = ""):
        self.api_key = api_key
        self.provider = provider
        self.model = model_override or provider["model"]

    @property
    def name(self) -> str:
        return f"{self.provider['name']} ({self.model})"

    async def generate(self, prompt: str) -> str:
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        if self.provider["name"] == "openrouter":
            headers["HTTP-Referer"] = "https://github.com/lucifin-lancelot"
            headers["X-Title"] = "Lucifin Lancelot"

        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.55,
            "top_p": 0.9,
            "max_tokens": 1200,
        }

        try:
            timeout = aiohttp.ClientTimeout(total=45)
            async with aiohttp.ClientSession(timeout=timeout) as session:
                async with session.post(self.provider["url"], headers=headers, json=payload) as r:
                    data = await r.json()
                    if r.status != 200:
                        msg = data.get("error", {}).get("message") if isinstance(data, dict) else str(data)
                        return f"⚠️ The Codex flickers, Guardian — {self.provider['name']} error {r.status}: `{msg}`"
                    text = (data["choices"][0]["message"]["content"] or "").strip()
        except Exception as e:
            return f"⚠️ The Codex flickers, Guardian — {self.provider['name']} error: `{type(e).__name__}: {e}`"

        if not text:
            return ("The Codex is silent on that path, Guardian. Try rephrasing your question, "
                    "or ask me something else about Omniheroes.")
        return text


def pick_provider(env_getter, preferred: str = "") -> tuple[AIClient, str]:
    """Return (client, provider_name). Raises if no key found."""
    order = PROVIDERS
    if preferred:
        order = sorted(PROVIDERS, key=lambda p: 0 if p["name"] == preferred.lower() else 1)
    for p in order:
        key = (env_getter(p["env"]) or "").strip()
        if key and not key.startswith("paste_"):
            return AIClient(key, p), p["name"]
    raise ValueError(
        "No free AI provider key found. Set one of: "
        + ", ".join(p["env"] for p in PROVIDERS)
        + " in your .env file."
    )

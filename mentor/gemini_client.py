"""Thin async wrapper around Google Gemini free API."""
import asyncio
import google.generativeai as genai

class GeminiClient:
    def __init__(self, api_key: str, model_name: str = "gemini-2.0-flash"):
        if not api_key:
            raise ValueError("GEMINI_API_KEY is empty")
        genai.configure(api_key=api_key)
        self.model = genai.GenerativeModel(
            model_name,
            generation_config={
                "temperature": 0.55,
                "top_p": 0.9,
                "max_output_tokens": 1200,
            },
            safety_settings={
                "HARASSMENT": "BLOCK_ONLY_HIGH",
                "HATE": "BLOCK_ONLY_HIGH",
                "SEXUAL": "BLOCK_ONLY_HIGH",
                "DANGEROUS": "BLOCK_ONLY_HIGH",
            },
        )

    async def generate(self, prompt: str) -> str:
        # google-generativeai is sync; run in a thread so we don't block the event loop
        def _run():
            resp = self.model.generate_content(prompt)
            try:
                return (resp.text or "").strip()
            except Exception:
                return ""
        try:
            text = await asyncio.to_thread(_run)
        except Exception as e:
            return f"⚠️ The Codex flickers, Guardian — Gemini API error: `{type(e).__name__}: {e}`"
        if not text:
            return ("The Codex is silent on that path, Guardian. Try rephrasing your question, "
                    "or ask me something else about Omniheroes.")
        return text

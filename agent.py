import os
from google import genai
from google.genai import types
from tools import make_system_prompt

DEFAULT_MODEL = "gemini-3.8-flash"


class StudyAgent:
    """Small study agent that selects a study task from the user's request."""

    def __init__(self, api_key=None, model=DEFAULT_MODEL):
        key = (api_key or os.getenv("GEMINI_API_KEY") or "").strip()
        if not key:
            raise ValueError(
                "Gemini API key missing. Add GEMINI_API_KEY to your .env file "
                "or enter it in the sidebar."
            )
        self.client = genai.Client(api_key=key)
        self.model = model

    def respond(self, prompt, pdf_text="", history=None):
        system = make_system_prompt(pdf_text)
        history_text = ""
        if history:
            recent = history[-8:]
            history_text = "\n".join(
                f"{m['role'].upper()}: {m['content']}" for m in recent
            )

        full_prompt = f"""
Recent conversation:
{history_text or "No previous messages."}

Student request:
{prompt}

Instructions:
- Identify the best task: answering, explaining, short-notes, or quiz generation.
- Complete the task directly; do not merely describe what you would do.
- If PDF context is provided, prioritize it and say when the answer is not present in it.
- Use simple student-friendly language. Use Hinglish if the student writes in Hinglish.
"""
        response = self.client.models.generate_content(
            model=self.model,
            contents=full_prompt,
            config=types.GenerateContentConfig(
                system_instruction=system,
                max_output_tokens=8192,
            ),
        )
        text = response.text
        if not text or not text.strip():
            raise RuntimeError("The model returned an empty response. Please try again.")
        return text

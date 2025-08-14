# utils.py
import ollama
import re
from typing import Any, Dict

def llama_complete(prompt: str, system_prompt: str) -> str:
    """Send prompt to Ollama and return only the clean assistant message text."""
    response = ollama.chat(
        model="llama3.1:8b",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": prompt}
        ]
    )
    try:
        return response["message"]["content"].strip()
    except (KeyError, TypeError):
        return str(response).strip()

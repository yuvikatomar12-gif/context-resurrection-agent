import os
import requests
from dotenv import load_dotenv

load_dotenv(dotenv_path=".env")

class Briefer:
    def __init__(self):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.url = "https://api.groq.com/openai/v1/chat/completions"

        if not self.api_key:
            raise ValueError("[Briefer] GROQ_API_KEY not found. Check your .env file.")

    def generate_briefing(self, snapshot: dict) -> str:
        prompt = f"""
You are a context restoration assistant. A user just returned after being away for {snapshot['idle_minutes']} minute(s).
Reconstruct their mental state in 3-4 sentences. Be specific, not generic. Sound like a helpful colleague, not a system log.

SNAPSHOT:
- Recent files: {snapshot['files']}
- Git branch: {snapshot['branch']}
- Last commit: {snapshot['last_commit']}
- Uncommitted changes: {snapshot['diff_summary']}
- Snapshot time: {snapshot['timestamp']}

Output format:
1. What they were working on (specific)
2. Where they left off (last concrete action)
3. What they should do next

Keep it under 60 words. Be direct and useful.
"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": "llama-3.3-70b-versatile",
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": 0.5
        }

        try:
            response = requests.post(self.url, headers=headers, json=data)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]

        except requests.exceptions.HTTPError as e:
            return f"[Briefer] API error: {e.response.status_code} — check your API key"
        except requests.exceptions.ConnectionError:
            return "[Briefer] No internet connection"
        except Exception as e:
            return f"[Briefer] Unexpected error: {str(e)}"
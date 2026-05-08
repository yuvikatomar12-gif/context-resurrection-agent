import os
import requests
import logging
from dotenv import load_dotenv

logger = logging.getLogger(__name__)
load_dotenv(dotenv_path=".env")

class Briefer:
    def __init__(self, config):
        self.api_key = os.getenv("GROQ_API_KEY")
        self.url = config.get("llm", "api_url", "https://api.groq.com/openai/v1/chat/completions")
        self.model_name = config.get("llm", "model_name", "llama-3.3-70b-versatile")
        self.temperature = config.get("llm", "temperature", 0.5)

        if not self.api_key:
            logger.error("[Briefer] GROQ_API_KEY not found. Check your .env file.")
            raise ValueError("[Briefer] GROQ_API_KEY not found.")

    def generate_briefing(self, snapshot: dict) -> str:
        mode = snapshot.get("mode", "work")
        idle_minutes = snapshot.get("idle_minutes", 0)

        if mode == "work":
            prompt = f"""
You are a context restoration assistant. A user just returned after being away for {idle_minutes} minute(s).
Reconstruct their mental state in 3-4 sentences. Be specific, not generic. Sound like a helpful colleague, not a system log.

SNAPSHOT:
- Recent files: {snapshot.get('files')}
- Git branch: {snapshot.get('branch')}
- Last commit: {snapshot.get('last_commit')}
- Uncommitted changes: {snapshot.get('diff_summary')}
- Diff snippet:
{snapshot.get('diff_snippet', 'No diff available')}
- Snapshot time: {snapshot.get('timestamp')}

Output format:
1. What they were working on (specific)
2. Where they left off (last concrete action)
3. What they should do next

Keep it under 60 words. Be direct and useful.
"""
        else:
            prompt = f"""
You are a personal context assistant. A user just returned to their computer after being away for {idle_minutes} minute(s).
Reconstruct what they were doing across their computer in 2-3 sentences. Sound like a helpful personal assistant.

SNAPSHOT:
- Recently active applications/windows (in order from most recent to oldest): {snapshot.get('recent_windows')}
- Snapshot time: {snapshot.get('timestamp')}

Tell them what they were just looking at or doing, and give a gentle suggestion on where they left off.
Keep it under 50 words. Be friendly and natural. Do not mention code unless they were using a code editor.
"""

        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }

        data = {
            "model": self.model_name,
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "temperature": self.temperature
        }

        try:
            logger.info(f"Generating briefing using model {self.model_name} for mode '{mode}'...")
            response = requests.post(self.url, headers=headers, json=data, timeout=10)
            response.raise_for_status()
            return response.json()["choices"][0]["message"]["content"]

        except requests.exceptions.HTTPError as e:
            logger.error(f"[Briefer] API error: {e.response.status_code}")
            return f"[Briefer] API error: {e.response.status_code} — check your API key"
        except requests.exceptions.ConnectionError:
            logger.error("[Briefer] No internet connection")
            return "[Briefer] No internet connection"
        except Exception as e:
            logger.error(f"[Briefer] Unexpected error: {str(e)}")
            return f"[Briefer] Unexpected error: {str(e)}"
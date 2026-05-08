# Context Resurrection Agent 🧠

> An autonomous AI agent that monitors your work, detects when you've been away, and delivers a 30-second briefing the moment you return — with zero manual input.

---

## The Problem

Every time you return from a meeting, lunch, or break — your brain spends **15–23 minutes** reconstructing what you were doing. You stare at your screen, open files one by one, re-read old notes.

This "resumption cost" is invisible because it doesn't feel like wasted time — it feels like getting back to work.

**Context Resurrection Agent eliminates that ramp-up entirely.**

---

## What's New in the Production Release 🚀
- **Modern UI**: Polished, dark-mode `customtkinter` modal popup instead of standard `tkinter`.
- **System Tray Integration**: Runs silently in the background with a tray icon. You can easily pause/resume monitoring or quit the application.
- **Smarter Context**: Captures real `git diff` snippets, not just file names, so the LLM gives highly accurate and specific instructions.
- **Configurable**: A new `config.yaml` file lets you customize idle thresholds, tracked extensions, LLM models, and more.
- **Thread-safe Architecture**: Heavy API calls run in the background, keeping your system fast and responsive.

---

## Project Structure

```
context-resurrection-agent/
│
├── agent/
│   ├── config_loader.py  # Loads settings from config.yaml
│   ├── watcher.py        # Watchdog file monitor
│   ├── idle.py           # Pynput mouse + keyboard idle detection
│   ├── git_context.py    # Git branch, commit, and diff snippets
│   ├── snapshot.py       # Builds unified context dictionary
│   ├── briefer.py        # Groq API Llama 3 LLM briefing generator
│   └── notifier.py       # CustomTkinter popup modal
│
├── main.py               # Entry point — Threading, UI, System Tray
├── config.yaml           # App configuration settings
├── .env                  # Your Groq API key
├── requirements.txt      # Dependencies
└── README.md
```

---

## Setup & Usage

1. **Install dependencies**: 
   ```bash
   pip install -r requirements.txt
   ```
2. **Add API Key**: Open `.env` and add your Groq API key:
   ```env
   GROQ_API_KEY=your_key_here
   ```
3. **Configure (Optional)**: Adjust `config.yaml` to change idle time threshold or monitored file types.
4. **Run**: 
   ```bash
   python main.py
   ```

The app will start monitoring in the background. An icon will appear in your system tray (bottom right).

---

## Tech Stack

| Purpose | Tool |
|---|---|
| File monitoring | `watchdog` |
| Idle detection | `pynput` |
| Git state | `gitpython` |
| UI & System Tray | `customtkinter` + `pystray` |
| AI briefing | Groq API + Llama 3 |

**Runs completely free** — Groq API has a free tier with no credit card required.

---

## License

MIT License — free to use, modify, and distribute.

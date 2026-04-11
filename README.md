# Context Resurrection Agent 🧠

> An autonomous AI agent that monitors your work, detects when you've been away, and delivers a 30-second briefing the moment you return — with zero manual input.

---

## The Problem

Every time you return from a meeting, lunch, or break — your brain spends **15–23 minutes** reconstructing what you were doing. You stare at your screen, open files one by one, re-read old notes.

This "resumption cost" is invisible because it doesn't feel like wasted time — it feels like getting back to work.

**Context Resurrection Agent eliminates that ramp-up entirely.**

---

## Demo

```
[Watcher] Started monitoring...
[Agent] Monitoring your work. Press Ctrl+C to stop.

[Idle] User went idle...

[Agent] Return detected — generating briefing...
```

> A popup appears bottom-right of your screen:

```
┌─────────────────────────────────────────┐
│  Context Resurrection Agent          X  │
│─────────────────────────────────────────│
│  Away: 12 min  |  Branch: feature/auth  │
│─────────────────────────────────────────│
│                                         │
│  You were fixing the login bug in       │
│  auth.py. You had just added the token  │
│  refresh logic and left an uncommitted  │
│  change in user_model.py. Next step:    │
│  write the test for the refresh flow.   │
│                                         │
│         [ Got it — dismiss ]            │
└─────────────────────────────────────────┘
```

---

## How It Works

### Two-phase agent loop

**Phase 1 — Passive Watch** (runs silently in background)
- File watcher tracks recently edited files
- Idle detector monitors mouse and keyboard silence
- Git monitor reads branch, last commit, uncommitted changes

**Phase 2 — Resurrection** (triggers on return)
- Return detected via mouse/keyboard activity
- Snapshot built from all collected context
- Sent to LLM → 30-second briefing generated
- Popup modal delivered to your screen

---

## Project Structure

```
context-resurrection-agent/
│
├── agent/
│   ├── watcher.py        # Watchdog file monitor + disk fallback
│   ├── idle.py           # Pynput mouse + keyboard idle detection
│   ├── git_context.py    # Git branch, commit, diff reader
│   ├── snapshot.py       # Builds unified context dictionary
│   ├── briefer.py        # Groq + Llama 3 LLM briefing generator
│   └── notifier.py       # Tkinter popup modal (bottom-right)
│
├── main.py               # Entry point — agent loop
├── .env                  # Your Groq API key (never commit this)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Purpose | Tool |
|---|---|
| File monitoring | `watchdog` |
| Idle detection | `pynput` |
| Git state | `gitpython` |
| AI briefing | Groq API + Llama 3.3 70B |
| Popup modal | `tkinter` (built into Python) |
| Environment | `python-dotenv` |

**Runs completely free** — Groq API has a free tier with no credit card required.


---

## Usage

1. Run `python main.py` while working on any project
2. Agent silently monitors your files, git state, and activity
3. Step away — go for lunch, attend a meeting, take a break
4. Come back and move your mouse
5. A briefing popup appears within seconds telling you exactly where you left off

**To stop the agent:** Press `Ctrl+C` in terminal

---

## What Makes This a True AI Agent

Most tools wait for you to ask. This agent:

- Runs **autonomously** — zero interaction needed during work
- **Perceives** multiple data sources simultaneously (files, git, time)
- **Decides** when you've been gone long enough to need a briefing
- **Acts** proactively before you even open a file

That's the core agentic loop: **Perception → Reasoning → Action**

---

## Future Roadmap

- [ ] Auto-start on system boot (background service)
- [ ] Support for non-developer users (writers, analysts, students)
- [ ] Browser tab context via Chrome DevTools Protocol
- [ ] Multi-project awareness
- [ ] Mobile notification support

---

## License

MIT License — free to use, modify, and distribute.

---

*"Context is the most valuable thing you lose every day. This agent gives it back."*

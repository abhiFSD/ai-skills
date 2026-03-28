# Stop Paying for Instagram Analytics. Build Your Own AI Reel Analyzer.

Sprout Social charges $199/month. Hootsuite charges $99/month. Iconosquare charges $49/month. All of them show you graphs and call it "insights."

None of them download your videos. None of them transcribe your content. None of them tell you WHY a reel went viral.

This skill file does all of that. For free. Locally. On your computer.

## What It Does

1. **Paste any reel URL** (Instagram, YouTube, TikTok — anything)
2. **Downloads the video** using yt-dlp
3. **Transcribes the audio** using OpenAI Whisper (runs locally, no API key needed)
4. **Saves everything to a SQLite database** — searchable, permanent
5. **Your AI agent analyzes** the hook, structure, and engagement triggers
6. **Generates reel ideas** you can shoot the same day

One message to your AI agent. That's it.

## The Stack

- **yt-dlp** — Downloads from any platform
- **ffmpeg** — Extracts audio from video
- **OpenAI Whisper** — Local speech-to-text (no API cost)
- **SQLite** — Lightweight database, no server needed
- **Any AI agent** — Claude Code, OpenClaw, Cursor, whatever you use

Total cost: **$0/month**

## Setup (5 Minutes)

### 1. Install Dependencies

```bash
# macOS
brew install ffmpeg
pip3 install yt-dlp openai-whisper

# Linux
sudo apt install ffmpeg
pip3 install yt-dlp openai-whisper

# Windows
# Install ffmpeg from https://ffmpeg.org/download.html
pip install yt-dlp openai-whisper
```

### 2. Drop the Skill File

If you're using **Claude Code** or **OpenClaw**, copy the [`skills/reel-analyzer/`](skills/reel-analyzer/) folder into your workspace:

```
your-workspace/
  skills/
    reel-analyzer/
      SKILL.md
      scripts/
        analyze_and_store.py
        query_db.py
```

If you're using **ChatGPT** or **Cursor**, paste the SKILL.md contents into your custom instructions or system prompt.

### 3. Use It

Tell your AI agent:
```
Analyze this reel: https://www.instagram.com/reel/EXAMPLE/
```

Or go bigger:
```
Analyze this 2-hour YouTube interview and give me 10 reel ideas from it.
```

It downloads, transcribes, stores, and analyzes — all in one message.

## Database

Everything gets stored in a local SQLite database at `~/reel-analyzer/data/reel-analyzer.db` (configurable in the scripts).

The database has one table:

| Column | Type | Description |
|--------|------|-------------|
| id | INTEGER | Auto-increment ID |
| url | TEXT | Original reel URL (unique) |
| platform | TEXT | instagram, youtube, tiktok, etc. |
| transcript | TEXT | Full JSON with timestamps + text |
| duration_seconds | REAL | Length of the video |
| analyzed_at | TEXT | When you analyzed it |
| notes | TEXT | Your tags or notes |
| owner | TEXT | "mine" or "other" |

### Query Your Database

```bash
# List all analyzed reels
python3 scripts/query_db.py list

# Get full transcript of a specific reel
python3 scripts/query_db.py get 5

# Search all transcripts for a keyword
python3 scripts/query_db.py search "vibe coding"

# Show stats
python3 scripts/query_db.py stats
```

### View in Browser

Want a visual database viewer? Install Datasette:

```bash
pip3 install datasette
python3 -m datasette ~/reel-analyzer/data/reel-analyzer.db --port 8321
```

Opens a web UI at `http://localhost:8321` — browse, search, filter all your analyzed reels.

## What You're Replacing

| Tool | Monthly Cost | What It Does | What's Missing |
|------|-------------|-------------|----------------|
| Sprout Social | $199 | Engagement graphs, scheduling | No transcripts, no content analysis |
| Hootsuite | $99 | Dashboard, scheduling | No video download, no AI analysis |
| Iconosquare | $49 | Reels metrics, benchmarks | No competitor transcripts |
| Later | $25 | Visual planning, basic stats | No content intelligence |
| Metricool | $18 | Analytics, competitor tracking | No transcript search |
| **This setup** | **$0** | **All of the above + transcripts + AI analysis + idea generation** | **Nothing** |

## Real Example

I pasted a 2-hour Diary of a CEO interview into my agent. In 30 seconds it:

- Transcribed 127,000 characters of speech
- Stored it in my database
- Generated 10 reel ideas with hooks
- Told me which ones match my viral formula

The top ideas: "Sam Altman changes his definition of AGI depending on who he's talking to" and "OpenAI's chief scientist thinks AI will treat humans like we treat animals."

That's from ONE video. Imagine doing this with 50 viral videos in your niche.

## How It Fits the Bigger Picture

This is one **skill file**. One markdown file that teaches your AI agent a new ability.

Add more skills and you replace more subscriptions:
- **Reel Analyzer** → replaces analytics tools ($49-199/mo)
- **Script Writer** → replaces copywriting tools ($30-100/mo)
- **Auto Scheduler** → replaces scheduling tools ($25-99/mo)
- **Comment Responder** → replaces engagement tools ($50-200/mo)

One AI subscription. Skill files. That's the whole game.

## Files

```
skills/
└── reel-analyzer/
    ├── SKILL.md                    # The skill definition
    └── scripts/
        ├── analyze_and_store.py    # Download + transcribe + store
        └── query_db.py             # Query the database
```

## More Skills

This repo will grow. More skill files coming — each one replaces a paid tool.

Star ⭐ and watch 👀 to get notified.

---

**Follow the build:** [Instagram](https://instagram.com/making_in_time_) · [GitHub](https://github.com/abhiFSD)

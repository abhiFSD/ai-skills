---
name: reel-analyzer
description: Download, transcribe, and analyze Instagram/YouTube reels and short videos. Use when user shares a reel URL or asks to analyze a video from Instagram, YouTube, TikTok, or similar platforms. Extracts audio, transcribes speech, stores analysis in local SQLite database, and provides content breakdown (hooks, structure, what works, how to adapt). Also use for querying previously analyzed reels.
---

# Reel Analyzer

Analyze social media reels/shorts. Downloads video, transcribes audio, stores in SQLite DB, cleans up video files.

## Quick Usage

### Analyze a reel
```bash
python3 <skill_dir>/scripts/analyze_and_store.py "<url>" "[optional notes]"
```
- Downloads video → extracts audio → transcribes with Whisper → stores in SQLite → deletes temp files
- If URL already analyzed, returns cached transcript (no re-download)
- Use `--mine` flag to tag a reel as your own content

### Query database
```bash
python3 <skill_dir>/scripts/query_db.py list          # List all analyzed reels
python3 <skill_dir>/scripts/query_db.py get <id>      # Get full transcript by ID
python3 <skill_dir>/scripts/query_db.py search <term> # Search transcripts
python3 <skill_dir>/scripts/query_db.py stats         # Show stats
```

## Database
- **Location:** `~/reel-analyzer/data/reel-analyzer.db`
- **Table:** reels (id, url, platform, transcript, duration_seconds, analyzed_at, notes, owner)
- Transcript stored as JSON with segments (timestamps) and full_text

## After Transcription — Provide Analysis
Once transcript is retrieved, analyze and present:
1. **Summary** — What the creator is saying
2. **Hook** — How they open (first 3 seconds)
3. **Structure** — The flow/beats of the video
4. **Why it works** — Engagement triggers (emotion, controversy, curiosity, proof)
5. **Adaptation** — How the user can adapt this format for their content

## Supported Platforms
Instagram, YouTube, TikTok, Twitter/X, Facebook — anything yt-dlp supports.

## Requirements
- `yt-dlp`: `pip3 install yt-dlp`
- `ffmpeg`: for audio extraction
- `whisper`: OpenAI Whisper for transcription (`pip3 install openai-whisper`)

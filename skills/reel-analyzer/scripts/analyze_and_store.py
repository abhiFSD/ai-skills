#!/usr/bin/env python3
"""Download, transcribe, analyze a reel and store in SQLite DB."""

import sys
import os
import json
import sqlite3
import subprocess
import shutil
from datetime import datetime

DB_PATH = os.path.expanduser("~/reel-analyzer/data/reel-analyzer.db")
TEMP_DIR = "/tmp/reel-analyzer"

def init_db():
    os.makedirs(os.path.dirname(DB_PATH), exist_ok=True)
    conn = sqlite3.connect(DB_PATH)
    conn.execute("""
        CREATE TABLE IF NOT EXISTS reels (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            url TEXT UNIQUE,
            platform TEXT,
            transcript TEXT,
            duration_seconds REAL,
            analyzed_at TEXT,
            notes TEXT,
            owner TEXT DEFAULT 'other'
        )
    """)
    conn.commit()
    return conn

def detect_platform(url):
    if "instagram.com" in url:
        return "instagram"
    elif "youtube.com" in url or "youtu.be" in url:
        return "youtube"
    elif "tiktok.com" in url:
        return "tiktok"
    elif "twitter.com" in url or "x.com" in url:
        return "twitter"
    elif "facebook.com" in url:
        return "facebook"
    return "unknown"

def download(url):
    os.makedirs(TEMP_DIR, exist_ok=True)
    video_path = os.path.join(TEMP_DIR, "reel.mp4")
    result = subprocess.run(
        ["python3", "-m", "yt_dlp", "-o", video_path, "--force-overwrites", url],
        capture_output=True, text=True, timeout=120
    )
    if not os.path.exists(video_path):
        print(f"❌ Download failed: {result.stderr[-200:]}")
        sys.exit(1)
    print("✅ Downloaded")
    return video_path

def extract_audio(video_path):
    audio_path = os.path.join(TEMP_DIR, "reel.wav")
    subprocess.run(
        ["ffmpeg", "-y", "-i", video_path, "-vn", "-acodec", "pcm_s16le", "-ar", "16000", "-ac", "1", audio_path],
        capture_output=True, timeout=60
    )
    return audio_path

def transcribe(audio_path):
    import whisper
    model = whisper.load_model("base")
    result = model.transcribe(audio_path, word_timestamps=True, language="en")
    
    segments = []
    for seg in result["segments"]:
        segments.append({
            "start": round(seg["start"], 1),
            "end": round(seg["end"], 1),
            "text": seg["text"].strip()
        })
    
    duration = result["segments"][-1]["end"] if result["segments"] else 0
    full_text = " ".join(s["text"] for s in segments)
    
    return {
        "segments": segments,
        "full_text": full_text,
        "duration": round(duration, 1)
    }

def cleanup():
    if os.path.exists(TEMP_DIR):
        shutil.rmtree(TEMP_DIR)
    print("🧹 Cleaned up temp files")

def main():
    if len(sys.argv) < 2:
        print("Usage: python3 analyze_and_store.py <url> [--mine] [notes]")
        sys.exit(1)
    
    url = sys.argv[1]
    
    # Parse flags
    is_mine = False
    notes_parts = []
    for arg in sys.argv[2:]:
        if arg == "--mine":
            is_mine = True
        else:
            notes_parts.append(arg)
    notes = " ".join(notes_parts)
    
    owner = "mine" if is_mine else "other"
    
    conn = init_db()
    
    # Check if already analyzed
    existing = conn.execute("SELECT id, transcript, duration_seconds, owner FROM reels WHERE url = ?", (url,)).fetchone()
    if existing:
        print(f"⚠️ Already analyzed (id={existing[0]})")
        transcript = json.loads(existing[1])
        for seg in transcript["segments"]:
            print(f"[{seg['start']}-{seg['end']}] {seg['text']}")
        print(f"\nDuration: {existing[2]}s")
        conn.close()
        return
    
    platform = detect_platform(url)
    print(f"📱 Platform: {platform} | Owner: {owner}")
    
    print("📥 Downloading...")
    video_path = download(url)
    
    print("🔊 Extracting audio...")
    audio_path = extract_audio(video_path)
    
    print("📝 Transcribing...")
    transcript = transcribe(audio_path)
    
    # Store in DB
    conn.execute(
        "INSERT INTO reels (url, platform, transcript, duration_seconds, analyzed_at, notes, owner) VALUES (?, ?, ?, ?, ?, ?, ?)",
        (url, platform, json.dumps(transcript), transcript["duration"], datetime.now().isoformat(), notes, owner)
    )
    conn.commit()
    
    # Print transcript
    for seg in transcript["segments"]:
        print(f"[{seg['start']}-{seg['end']}] {seg['text']}")
    
    print(f"\nDuration: {transcript['duration']}s")
    print(f"✅ Saved to database (platform: {platform})")
    
    cleanup()
    conn.close()

if __name__ == "__main__":
    main()

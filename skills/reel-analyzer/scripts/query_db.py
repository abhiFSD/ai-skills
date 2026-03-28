#!/usr/bin/env python3
"""Query the reel analyzer database."""

import sys
import os
import json
import sqlite3

DB_PATH = os.path.expanduser("~/reel-analyzer/data/reel-analyzer.db")

def main():
    if not os.path.exists(DB_PATH):
        print("No database found. Analyze some reels first.")
        sys.exit(1)
    
    conn = sqlite3.connect(DB_PATH)
    action = sys.argv[1] if len(sys.argv) > 1 else "list"
    
    if action == "list":
        filter_owner = sys.argv[2] if len(sys.argv) > 2 else None
        if filter_owner:
            rows = conn.execute("SELECT id, platform, duration_seconds, analyzed_at, owner, url FROM reels WHERE owner = ? ORDER BY analyzed_at DESC", (filter_owner,)).fetchall()
        else:
            rows = conn.execute("SELECT id, platform, duration_seconds, analyzed_at, owner, url FROM reels ORDER BY analyzed_at DESC").fetchall()
        print(f"📊 {len(rows)} reels:\n")
        for row in rows:
            tag = "🔵 MINE" if row[4] == "mine" else "⚪ OTHER"
            print(f"  #{row[0]} | {tag} | {row[1]:>10} | {row[2]:>5.0f}s | {row[3][:10]} | {row[5][:60]}")
    
    elif action == "get" and len(sys.argv) > 2:
        reel_id = sys.argv[2]
        row = conn.execute("SELECT url, platform, transcript, duration_seconds, analyzed_at, notes, owner FROM reels WHERE id = ?", (reel_id,)).fetchone()
        if row:
            transcript = json.loads(row[2])
            tag = "🔵 MINE" if row[6] == "mine" else "⚪ OTHER"
            print(f"URL: {row[0]}")
            print(f"Platform: {row[1]} | Owner: {tag}")
            print(f"Duration: {row[3]}s")
            print(f"Analyzed: {row[4]}")
            if row[5]:
                print(f"Notes: {row[5]}")
            print(f"\nTranscript:\n{transcript['full_text']}")
        else:
            print(f"Reel #{reel_id} not found")
    
    elif action == "search" and len(sys.argv) > 2:
        query = " ".join(sys.argv[2:])
        rows = conn.execute("SELECT id, platform, transcript, url, owner FROM reels WHERE transcript LIKE ?", (f"%{query}%",)).fetchall()
        print(f"🔍 Found {len(rows)} reels matching '{query}':\n")
        for row in rows:
            transcript = json.loads(row[2])
            tag = "🔵 MINE" if row[4] == "mine" else "⚪ OTHER"
            print(f"  #{row[0]} | {tag} | {row[1]} | {row[3][:60]}")
            print(f"    {transcript['full_text'][:150]}...\n")
    
    elif action == "stats":
        total = conn.execute("SELECT COUNT(*), AVG(duration_seconds) FROM reels").fetchone()
        mine = conn.execute("SELECT COUNT(*), AVG(duration_seconds) FROM reels WHERE owner = 'mine'").fetchone()
        others = conn.execute("SELECT COUNT(*), AVG(duration_seconds) FROM reels WHERE owner != 'mine'").fetchone()
        platforms = conn.execute("SELECT platform, COUNT(*) FROM reels GROUP BY platform").fetchall()
        
        print(f"📊 Total reels: {total[0]} (avg {total[1]:.0f}s)")
        print(f"🔵 My reels: {mine[0]} (avg {mine[1]:.0f}s)" if mine[0] else "🔵 My reels: 0")
        print(f"⚪ Other reels: {others[0]} (avg {others[1]:.0f}s)" if others[0] else "⚪ Other reels: 0")
        print(f"\nBy platform:")
        for p in platforms:
            print(f"   {p[0]}: {p[1]}")
    
    elif action == "compare":
        mine = conn.execute("SELECT AVG(duration_seconds), COUNT(*) FROM reels WHERE owner = 'mine'").fetchone()
        others = conn.execute("SELECT AVG(duration_seconds), COUNT(*) FROM reels WHERE owner != 'mine'").fetchone()
        print(f"📊 COMPARISON:")
        print(f"🔵 Your reels: {mine[1]} analyzed | avg duration: {mine[0]:.0f}s" if mine[0] else "🔵 No reels analyzed yet")
        print(f"⚪ Others: {others[1]} analyzed | avg duration: {others[0]:.0f}s" if others[0] else "⚪ No other reels analyzed yet")
    
    conn.close()

if __name__ == "__main__":
    main()

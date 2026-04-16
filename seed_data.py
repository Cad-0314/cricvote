"""
seed_data.py — Sample Player Data for CricVote
===============================================
Run this file directly to populate the database with 20 sample players.
Uses realistic stats inspired by famous cricket players.

Usage:
    python seed_data.py
"""

from database import init_db, get_db, get_player_count

SAMPLE_PLAYERS = [
    # ── Batsmen ───────────────────────────────────────────────────
    {
        "name": "Virat Kohli", "role": "Batsman",
        "batting_avg": 53.5, "strike_rate": 93.2, "bowling_avg": 0, "economy": 0,
        "wickets": 4, "recent_form": 8.5, "matches_played": 280, "speciality": "None"
    },
    {
        "name": "Rohit Sharma", "role": "Batsman",
        "batting_avg": 48.6, "strike_rate": 90.1, "bowling_avg": 0, "economy": 0,
        "wickets": 1, "recent_form": 7.0, "matches_played": 265, "speciality": "None"
    },
    {
        "name": "Shubman Gill", "role": "Batsman",
        "batting_avg": 47.8, "strike_rate": 99.5, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 9.0, "matches_played": 48, "speciality": "None"
    },
    {
        "name": "KL Rahul", "role": "Batsman",
        "batting_avg": 40.2, "strike_rate": 86.3, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 6.5, "matches_played": 72, "speciality": "None"
    },
    {
        "name": "Suryakumar Yadav", "role": "Batsman",
        "batting_avg": 44.3, "strike_rate": 168.9, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 8.8, "matches_played": 65, "speciality": "None"
    },
    {
        "name": "Shreyas Iyer", "role": "Batsman",
        "batting_avg": 42.7, "strike_rate": 98.1, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 7.2, "matches_played": 40, "speciality": "None"
    },

    # ── Wicket-Keepers ────────────────────────────────────────────
    {
        "name": "Rishabh Pant", "role": "Wicket-Keeper",
        "batting_avg": 43.8, "strike_rate": 145.0, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 8.0, "matches_played": 75, "speciality": "None"
    },
    {
        "name": "KS Bharat", "role": "Wicket-Keeper",
        "batting_avg": 28.5, "strike_rate": 72.4, "bowling_avg": 0, "economy": 0,
        "wickets": 0, "recent_form": 5.5, "matches_played": 12, "speciality": "None"
    },

    # ── All-Rounders ──────────────────────────────────────────────
    {
        "name": "Hardik Pandya", "role": "All-Rounder",
        "batting_avg": 32.5, "strike_rate": 130.4, "bowling_avg": 32.0, "economy": 8.2,
        "wickets": 72, "recent_form": 7.5, "matches_played": 92, "speciality": "Pace"
    },
    {
        "name": "Ravindra Jadeja", "role": "All-Rounder",
        "batting_avg": 36.2, "strike_rate": 87.3, "bowling_avg": 30.5, "economy": 4.9,
        "wickets": 195, "recent_form": 8.2, "matches_played": 180, "speciality": "Spin"
    },
    {
        "name": "Axar Patel", "role": "All-Rounder",
        "batting_avg": 28.1, "strike_rate": 112.0, "bowling_avg": 28.7, "economy": 5.2,
        "wickets": 85, "recent_form": 7.8, "matches_played": 55, "speciality": "Spin"
    },
    {
        "name": "Washington Sundar", "role": "All-Rounder",
        "batting_avg": 24.5, "strike_rate": 82.6, "bowling_avg": 35.0, "economy": 5.8,
        "wickets": 42, "recent_form": 6.8, "matches_played": 30, "speciality": "Spin"
    },

    # ── Bowlers ───────────────────────────────────────────────────
    {
        "name": "Jasprit Bumrah", "role": "Bowler",
        "batting_avg": 5.2, "strike_rate": 45.0, "bowling_avg": 21.3, "economy": 4.5,
        "wickets": 165, "recent_form": 9.5, "matches_played": 85, "speciality": "Pace"
    },
    {
        "name": "Mohammed Shami", "role": "Bowler",
        "batting_avg": 8.5, "strike_rate": 56.0, "bowling_avg": 25.2, "economy": 5.3,
        "wickets": 230, "recent_form": 7.0, "matches_played": 110, "speciality": "Swing"
    },
    {
        "name": "Mohammed Siraj", "role": "Bowler",
        "batting_avg": 4.1, "strike_rate": 32.0, "bowling_avg": 27.5, "economy": 5.5,
        "wickets": 95, "recent_form": 7.5, "matches_played": 45, "speciality": "Pace"
    },
    {
        "name": "Kuldeep Yadav", "role": "Bowler",
        "batting_avg": 6.0, "strike_rate": 50.0, "bowling_avg": 26.8, "economy": 5.0,
        "wickets": 120, "recent_form": 8.5, "matches_played": 65, "speciality": "Spin"
    },
    {
        "name": "Yuzvendra Chahal", "role": "Bowler",
        "batting_avg": 3.5, "strike_rate": 42.0, "bowling_avg": 27.0, "economy": 5.5,
        "wickets": 130, "recent_form": 6.0, "matches_played": 80, "speciality": "Spin"
    },
    {
        "name": "Arshdeep Singh", "role": "Bowler",
        "batting_avg": 2.0, "strike_rate": 40.0, "bowling_avg": 24.8, "economy": 7.8,
        "wickets": 60, "recent_form": 8.0, "matches_played": 50, "speciality": "Pace"
    },
    {
        "name": "Prasidh Krishna", "role": "Bowler",
        "batting_avg": 3.8, "strike_rate": 30.0, "bowling_avg": 28.0, "economy": 6.0,
        "wickets": 40, "recent_form": 6.5, "matches_played": 25, "speciality": "Pace"
    },
    {
        "name": "Ravichandran Ashwin", "role": "Bowler",
        "batting_avg": 26.5, "strike_rate": 60.0, "bowling_avg": 24.0, "economy": 4.8,
        "wickets": 500, "recent_form": 7.0, "matches_played": 200, "speciality": "Spin"
    },
]


def seed_database():
    """Populate the database with sample players if empty."""
    init_db()

    if get_player_count() > 0:
        print("[SKIP] Database already has players. Skipping seed.")
        return

    conn = get_db()
    for player in SAMPLE_PLAYERS:
        conn.execute('''
            INSERT INTO players (name, role, batting_avg, strike_rate, bowling_avg,
                                 economy, wickets, recent_form, matches_played, speciality)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
        ''', (
            player['name'], player['role'], player['batting_avg'], player['strike_rate'],
            player['bowling_avg'], player['economy'], player['wickets'],
            player['recent_form'], player['matches_played'], player['speciality']
        ))

    conn.commit()
    conn.close()
    print(f"[OK] Seeded {len(SAMPLE_PLAYERS)} players into the database.")


if __name__ == '__main__':
    seed_database()

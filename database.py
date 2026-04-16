"""
database.py — SQLite Database Setup & CRUD Operations
=====================================================
Handles all database interactions for the CricVote system.
Uses Python's built-in sqlite3 module (no external DB needed).
"""

import sqlite3
import os

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'cricvote.db')


def get_db():
    """Create a new database connection."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row  # Return rows as dictionaries
    conn.execute("PRAGMA foreign_keys = ON")
    return conn


def init_db():
    """Initialize the database schema."""
    conn = get_db()
    cursor = conn.cursor()

    cursor.execute('''
        CREATE TABLE IF NOT EXISTS players (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            name TEXT NOT NULL,
            role TEXT NOT NULL CHECK(role IN ('Batsman', 'Bowler', 'All-Rounder', 'Wicket-Keeper')),
            batting_avg REAL DEFAULT 0.0,
            strike_rate REAL DEFAULT 0.0,
            bowling_avg REAL DEFAULT 0.0,
            economy REAL DEFAULT 0.0,
            wickets INTEGER DEFAULT 0,
            recent_form REAL DEFAULT 5.0 CHECK(recent_form >= 0 AND recent_form <= 10),
            matches_played INTEGER DEFAULT 0,
            speciality TEXT DEFAULT 'None' CHECK(speciality IN ('None', 'Spin', 'Pace', 'Swing', 'Medium')),
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    ''')

    conn.commit()
    conn.close()


# ─── CRUD Operations ──────────────────────────────────────────────

def get_all_players():
    """Fetch all players from the database."""
    conn = get_db()
    players = conn.execute('SELECT * FROM players ORDER BY name ASC').fetchall()
    conn.close()
    return [dict(p) for p in players]


def get_player_by_id(player_id):
    """Fetch a single player by ID."""
    conn = get_db()
    player = conn.execute('SELECT * FROM players WHERE id = ?', (player_id,)).fetchone()
    conn.close()
    return dict(player) if player else None


def add_player(data):
    """Insert a new player into the database."""
    conn = get_db()
    conn.execute('''
        INSERT INTO players (name, role, batting_avg, strike_rate, bowling_avg, economy,
                             wickets, recent_form, matches_played, speciality)
        VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
    ''', (
        data['name'], data['role'],
        float(data.get('batting_avg', 0)),
        float(data.get('strike_rate', 0)),
        float(data.get('bowling_avg', 0)),
        float(data.get('economy', 0)),
        int(data.get('wickets', 0)),
        float(data.get('recent_form', 5)),
        int(data.get('matches_played', 0)),
        data.get('speciality', 'None')
    ))
    conn.commit()
    conn.close()


def update_player(player_id, data):
    """Update an existing player's details."""
    conn = get_db()
    conn.execute('''
        UPDATE players SET name=?, role=?, batting_avg=?, strike_rate=?, bowling_avg=?,
               economy=?, wickets=?, recent_form=?, matches_played=?, speciality=?
        WHERE id=?
    ''', (
        data['name'], data['role'],
        float(data.get('batting_avg', 0)),
        float(data.get('strike_rate', 0)),
        float(data.get('bowling_avg', 0)),
        float(data.get('economy', 0)),
        int(data.get('wickets', 0)),
        float(data.get('recent_form', 5)),
        int(data.get('matches_played', 0)),
        data.get('speciality', 'None'),
        player_id
    ))
    conn.commit()
    conn.close()


def delete_player(player_id):
    """Delete a player from the database."""
    conn = get_db()
    conn.execute('DELETE FROM players WHERE id = ?', (player_id,))
    conn.commit()
    conn.close()


def get_player_count():
    """Return total number of players."""
    conn = get_db()
    count = conn.execute('SELECT COUNT(*) FROM players').fetchone()[0]
    conn.close()
    return count


def get_role_distribution():
    """Return count of players by role."""
    conn = get_db()
    rows = conn.execute('SELECT role, COUNT(*) as count FROM players GROUP BY role').fetchall()
    conn.close()
    return {row['role']: row['count'] for row in rows}

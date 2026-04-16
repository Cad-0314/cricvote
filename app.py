"""
app.py — CricVote: Cricket Player Recommendation System
========================================================
Main Flask application. Run with:  python app.py

Routes:
  /                 → Dashboard
  /players          → Player list (CRUD)
  /players/add      → Add player form
  /players/edit/<id>→ Edit player form
  /players/delete/<id> → Delete player
  /recommend        → Recommendation page
  /api/recommend    → JSON API for recommendations
  /api/stats        → JSON API for dashboard stats
"""

from flask import Flask, render_template, request, redirect, url_for, jsonify
from database import init_db, get_all_players, get_player_by_id, add_player, update_player, delete_player, get_player_count, get_role_distribution
from recommender import recommend_xi
from seed_data import seed_database

app = Flask(__name__)
app.secret_key = 'cricvote-secret-key-2024'


# ─── Initialise DB + Seed on startup ─────────────────────────────

with app.app_context():
    init_db()
    seed_database()


# ─── Page Routes ──────────────────────────────────────────────────

@app.route('/')
def dashboard():
    """Dashboard page showing overview stats."""
    players = get_all_players()
    stats = {
        'total_players': len(players),
        'roles': get_role_distribution(),
        'avg_form': round(sum(p['recent_form'] for p in players) / len(players), 1) if players else 0,
        'top_performers': sorted(players, key=lambda p: p['recent_form'], reverse=True)[:5]
    }
    return render_template('index.html', stats=stats, players=players)


@app.route('/players')
def player_list():
    """List all players with search and filter."""
    role_filter = request.args.get('role', 'All')
    players = get_all_players()
    if role_filter != 'All':
        players = [p for p in players if p['role'] == role_filter]
    return render_template('players.html', players=players, current_role=role_filter)


@app.route('/players/add', methods=['GET', 'POST'])
def player_add():
    """Add a new player."""
    if request.method == 'POST':
        add_player(request.form)
        return redirect(url_for('player_list'))
    return render_template('player_form.html', player=None, action='Add')


@app.route('/players/edit/<int:player_id>', methods=['GET', 'POST'])
def player_edit(player_id):
    """Edit an existing player."""
    player = get_player_by_id(player_id)
    if not player:
        return redirect(url_for('player_list'))
    if request.method == 'POST':
        update_player(player_id, request.form)
        return redirect(url_for('player_list'))
    return render_template('player_form.html', player=player, action='Edit')


@app.route('/players/delete/<int:player_id>', methods=['POST'])
def player_delete(player_id):
    """Delete a player."""
    delete_player(player_id)
    return redirect(url_for('player_list'))


@app.route('/recommend')
def recommend_page():
    """Recommendation page with match condition inputs."""
    players = get_all_players()
    return render_template('recommend.html', players=players)


# ─── API Routes ───────────────────────────────────────────────────

@app.route('/api/recommend', methods=['POST'])
def api_recommend():
    """
    API endpoint for generating recommendations.
    
    Expects JSON:
    {
        "format": "T20" | "ODI" | "Test",
        "pitch": "Spin" | "Pace" | "Balanced",
        "preferred": [1, 5, 12]  // optional player IDs
    }
    
    Returns JSON with all players scored + selected flag.
    """
    data = request.get_json()
    match_format = data.get('format', 'ODI')
    pitch_type = data.get('pitch', 'Balanced')
    preferred = data.get('preferred', [])

    all_players = get_all_players()

    if len(all_players) < 11:
        return jsonify({'error': 'Need at least 11 players in the database.'}), 400

    results = recommend_xi(all_players, match_format, pitch_type, preferred)
    
    selected = [p for p in results if p.get('selected')]
    bench = [p for p in results if not p.get('selected')]

    return jsonify({
        'selected': selected,
        'bench': bench,
        'format': match_format,
        'pitch': pitch_type
    })


@app.route('/api/stats')
def api_stats():
    """API endpoint for dashboard chart data."""
    players = get_all_players()
    roles = get_role_distribution()
    
    # Form distribution
    form_ranges = {'Excellent (8-10)': 0, 'Good (6-8)': 0, 'Average (4-6)': 0, 'Poor (0-4)': 0}
    for p in players:
        f = p['recent_form']
        if f >= 8:
            form_ranges['Excellent (8-10)'] += 1
        elif f >= 6:
            form_ranges['Good (6-8)'] += 1
        elif f >= 4:
            form_ranges['Average (4-6)'] += 1
        else:
            form_ranges['Poor (0-4)'] += 1

    return jsonify({
        'roles': roles,
        'form_distribution': form_ranges,
        'players': [{'name': p['name'], 'form': p['recent_form'], 'role': p['role']} for p in players]
    })


# ─── Run Server ──────────────────────────────────────────────────

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0', port=5000)

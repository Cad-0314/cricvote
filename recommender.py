"""
recommender.py — Cricket Playing XI Recommendation Engine
=========================================================
Uses a weighted scoring system to recommend the best playing XI.

Weights:
  - Recent Form:              40%
  - Career Stats:             30%
  - Match Condition Fit:      20%
  - User Preference (bonus):  10%

The engine picks a balanced XI:
  - 1 Wicket-Keeper
  - 4-5 Batsmen
  - 1-2 All-Rounders
  - 3-4 Bowlers
  Total = 11
"""


# ─── Weight Constants ─────────────────────────────────────────────

W_RECENT_FORM = 0.40
W_CAREER_STATS = 0.30
W_MATCH_CONDITION = 0.20
W_USER_PREFERENCE = 0.10


# ─── Normalisation Helpers ────────────────────────────────────────

def _safe_max(values, default=1):
    """Return max of values, avoiding division by zero."""
    m = max(values) if values else default
    return m if m > 0 else default


def _normalise(value, max_val):
    """Normalise a value to 0-10 scale."""
    if max_val == 0:
        return 0
    return min((value / max_val) * 10, 10)


# ─── Score Calculators ────────────────────────────────────────────

def _career_score(player, all_players):
    """
    Calculate career stats score (0-10) based on player role.
    Batsman  → batting_avg (60%) + strike_rate (40%)
    Bowler   → wickets (50%) + inverse_economy (50%)
    All-R    → batting (40%) + bowling (40%) + fielding bonus (20%)
    WK       → batting_avg (70%) + matches (30%)
    """
    role = player['role']

    max_bat_avg = _safe_max([p['batting_avg'] for p in all_players])
    max_sr = _safe_max([p['strike_rate'] for p in all_players])
    max_wickets = _safe_max([p['wickets'] for p in all_players])
    max_matches = _safe_max([p['matches_played'] for p in all_players])

    # Economy — lower is better, so we invert
    economies = [p['economy'] for p in all_players if p['economy'] > 0]
    min_economy = min(economies) if economies else 1
    max_economy = max(economies) if economies else 10

    bat_norm = _normalise(player['batting_avg'], max_bat_avg)
    sr_norm = _normalise(player['strike_rate'], max_sr)
    wkt_norm = _normalise(player['wickets'], max_wickets)
    match_norm = _normalise(player['matches_played'], max_matches)

    # Economy score: lower economy = higher score
    if player['economy'] > 0 and max_economy > min_economy:
        eco_norm = 10 * (1 - (player['economy'] - min_economy) / (max_economy - min_economy))
    elif player['economy'] > 0:
        eco_norm = 7  # only one bowler / all same
    else:
        eco_norm = 0

    if role == 'Batsman':
        return bat_norm * 0.6 + sr_norm * 0.4
    elif role == 'Bowler':
        return wkt_norm * 0.5 + eco_norm * 0.5
    elif role == 'All-Rounder':
        return bat_norm * 0.35 + sr_norm * 0.15 + wkt_norm * 0.25 + eco_norm * 0.25
    elif role == 'Wicket-Keeper':
        return bat_norm * 0.7 + match_norm * 0.3
    return 5


def _match_condition_score(player, match_format, pitch_type):
    """
    Score based on how well a player fits the match conditions.
    
    Format effects:
      T20  → higher strike_rate value
      Test → higher batting_avg, bowling_avg value
      ODI  → balanced
    
    Pitch effects:
      Spin     → spin bowlers get +3 bonus
      Pace     → pace/swing bowlers get +3 bonus
      Balanced → no bonus
    """
    score = 5.0  # baseline

    role = player['role']
    speciality = player.get('speciality', 'None')

    # ── Format adjustments ──
    if match_format == 'T20':
        if role in ('Batsman', 'Wicket-Keeper', 'All-Rounder'):
            # Reward high strike rate
            if player['strike_rate'] >= 140:
                score += 2
            elif player['strike_rate'] >= 120:
                score += 1
        if role in ('Bowler', 'All-Rounder'):
            # Reward low economy
            if 0 < player['economy'] <= 7:
                score += 2
            elif 0 < player['economy'] <= 8:
                score += 1

    elif match_format == 'Test':
        if role in ('Batsman', 'Wicket-Keeper', 'All-Rounder'):
            # Reward high batting average (patience)
            if player['batting_avg'] >= 45:
                score += 2
            elif player['batting_avg'] >= 35:
                score += 1
        if role in ('Bowler', 'All-Rounder'):
            # Reward high wicket count (endurance)
            if player['wickets'] >= 150:
                score += 2
            elif player['wickets'] >= 80:
                score += 1

    elif match_format == 'ODI':
        if role in ('Batsman', 'Wicket-Keeper', 'All-Rounder'):
            if player['batting_avg'] >= 40 and player['strike_rate'] >= 85:
                score += 2
            elif player['batting_avg'] >= 30:
                score += 1
        if role in ('Bowler', 'All-Rounder'):
            if player['wickets'] >= 100 and player['economy'] <= 5.5:
                score += 2
            elif player['wickets'] >= 50:
                score += 1

    # ── Pitch adjustments ──
    if pitch_type == 'Spin':
        if speciality == 'Spin':
            score += 3
        elif speciality in ('Pace', 'Swing'):
            score -= 1
    elif pitch_type == 'Pace':
        if speciality in ('Pace', 'Swing'):
            score += 3
        elif speciality == 'Spin':
            score -= 1

    return min(max(score, 0), 10)


def _user_pref_score(player, preferred_players):
    """Give bonus to user-preferred players."""
    if player['id'] in preferred_players:
        return 10
    return 5


# ─── Main Recommendation Function ────────────────────────────────

def recommend_xi(all_players, match_format='ODI', pitch_type='Balanced', preferred_ids=None):
    """
    Recommend the best playing XI from the player pool.
    
    Args:
        all_players:    list of player dicts from DB
        match_format:   'T20', 'ODI', or 'Test'
        pitch_type:     'Spin', 'Pace', or 'Balanced'
        preferred_ids:  list of player IDs the user prefers
    
    Returns:
        list of player dicts with added 'total_score' and component scores,
        sorted descending by total_score; top 11 form the recommended XI.
    """
    if preferred_ids is None:
        preferred_ids = []

    scored_players = []

    for player in all_players:
        # 1) Recent form score (already 0-10 from DB)
        form_score = float(player['recent_form'])

        # 2) Career stats score
        career = _career_score(player, all_players)

        # 3) Match condition score
        condition = _match_condition_score(player, match_format, pitch_type)

        # 4) User preference score
        pref = _user_pref_score(player, preferred_ids)

        # Weighted total
        total = (
            W_RECENT_FORM * form_score +
            W_CAREER_STATS * career +
            W_MATCH_CONDITION * condition +
            W_USER_PREFERENCE * pref
        )

        scored_players.append({
            **player,
            'form_score': round(form_score, 2),
            'career_score': round(career, 2),
            'condition_score': round(condition, 2),
            'pref_score': round(pref, 2),
            'total_score': round(total, 2),
        })

    # Sort all by total score descending
    scored_players.sort(key=lambda p: p['total_score'], reverse=True)

    # ── Pick balanced XI ──
    selected = []
    remaining = list(scored_players)

    def pick_top(role, count):
        """Pick top N players of a given role from remaining pool."""
        picked = []
        for p in list(remaining):
            if p['role'] == role and len(picked) < count:
                picked.append(p)
                remaining.remove(p)
        return picked

    # 1 Wicket-Keeper (mandatory)
    selected += pick_top('Wicket-Keeper', 1)

    # Determine composition based on available players
    wk_count = len([p for p in selected if p['role'] == 'Wicket-Keeper'])
    
    # Pick All-Rounders first (flexible slots)
    selected += pick_top('All-Rounder', 2)
    ar_count = len([p for p in selected if p['role'] == 'All-Rounder'])

    # Adjust batsmen/bowlers based on all-rounders picked
    if ar_count >= 2:
        selected += pick_top('Batsman', 4)
        selected += pick_top('Bowler', 4)
    elif ar_count == 1:
        selected += pick_top('Batsman', 5)
        selected += pick_top('Bowler', 4)
    else:
        selected += pick_top('Batsman', 5)
        selected += pick_top('Bowler', 5)

    # Fill remaining slots from top remaining
    while len(selected) < 11 and remaining:
        selected.append(remaining.pop(0))

    # Mark selected vs bench
    selected_ids = {p['id'] for p in selected}
    for p in scored_players:
        p['selected'] = p['id'] in selected_ids

    return scored_players

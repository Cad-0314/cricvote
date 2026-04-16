# 🏏 CricVote — Cricket Player Recommendation System

> A smart cricket team selection tool that recommends the **best Playing XI** based on player stats, recent form, and match conditions using a weighted scoring algorithm.

**College Project** | Built with Python Flask + SQLite + Chart.js

---

## 📸 Features

| Feature | Description |
|---------|-------------|
| 📊 **Dashboard** | Overview with stat cards, charts (role distribution, form analysis) |
| 👤 **Player Management** | Full CRUD — Add, Edit, Delete players with detailed stats |
| ⭐ **Smart Recommendations** | Weighted scoring engine picks optimal Playing XI |
| 🏟️ **Match Conditions** | Select format (T20/ODI/Test) and pitch type (Spin/Pace/Balanced) |
| 📌 **User Preferences** | Optionally force-include preferred players |
| 📈 **Interactive Charts** | Chart.js visualisations for scores and team composition |
| 🌙 **Dark Theme** | Modern, premium dark UI with cricket-inspired palette |

---

## 🗂️ Project Structure

```
cricvote/
├── app.py                  # Main Flask application (routes & API)
├── database.py             # SQLite database setup & CRUD operations
├── recommender.py          # Recommendation engine (weighted scoring)
├── seed_data.py            # 20 sample Indian cricket players
├── requirements.txt        # Python dependencies
├── render.yaml             # Render.com deployment config
├── .gitignore              # Git ignore rules
├── README.md               # This file
│
├── static/
│   ├── css/
│   │   └── style.css       # Complete dark-theme stylesheet
│   └── js/
│       └── app.js          # Frontend interactions
│
└── templates/
    ├── base.html            # Base layout (navbar + footer)
    ├── index.html           # Dashboard page
    ├── players.html         # Player list with filters
    ├── player_form.html     # Add/Edit player form
    └── recommend.html       # Recommendation page
```

---

## 🚀 Quick Setup (Local)

### Prerequisites
- **Python 3.8+** installed ([python.org](https://www.python.org/downloads/))
- **pip** (comes with Python)

### Steps

```bash
# 1. Clone the repository
git clone https://github.com/YOUR_USERNAME/cricvote.git
cd cricvote

# 2. (Optional) Create a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Run the application
python app.py
```

**That's it!** Open your browser to: **http://localhost:5000**

> The database (`cricvote.db`) and sample data are created automatically on first run.

---

## 🌐 Deploy on Render.com

1. Push your code to a GitHub repository
2. Go to [render.com](https://render.com) → **New** → **Web Service**
3. Connect your GitHub repo
4. Render will auto-detect `render.yaml` and configure everything
5. Click **Deploy** — your app will be live in ~2 minutes!

**Important:** The free tier on Render may have cold starts (first load takes ~30s).

---

## 🧠 How the Recommendation Engine Works

### Weighted Scoring Formula

Each player gets a **total score** calculated as:

```
Total Score = (Recent Form × 0.40) + (Career Stats × 0.30) 
            + (Match Conditions × 0.20) + (User Preference × 0.10)
```

### Score Components Explained

| Component | Weight | What It Measures |
|-----------|--------|------------------|
| **Recent Form** | 40% | Current performance (0-10 scale from DB) |
| **Career Stats** | 30% | Normalised batting avg, strike rate, wickets, economy |
| **Match Conditions** | 20% | How well the player suits the format + pitch type |
| **User Preference** | 10% | Bonus for user-selected "must-include" players |

### Career Stats Calculation (by role)

| Role | Formula |
|------|---------|
| **Batsman** | `batting_avg × 0.6 + strike_rate × 0.4` |
| **Bowler** | `wickets × 0.5 + inverse_economy × 0.5` |
| **All-Rounder** | `batting × 0.35 + SR × 0.15 + wickets × 0.25 + economy × 0.25` |
| **Wicket-Keeper** | `batting_avg × 0.7 + experience × 0.3` |

### Match Condition Adjustments

| Format | Favours |
|--------|---------|
| **T20** | High strike rate batsmen, low economy bowlers |
| **ODI** | Balanced batting avg + strike rate, consistent bowlers |
| **Test** | High batting avg, high wicket-takers |

| Pitch | Favours |
|-------|---------|
| **Spin** | Spin bowlers get +3 bonus, pace bowlers get -1 |
| **Pace** | Pace/Swing bowlers get +3 bonus, spinners get -1 |
| **Balanced** | No adjustments |

### Team Composition Rules

The engine picks a balanced XI:
- **1** Wicket-Keeper (mandatory)
- **2** All-Rounders (if available)
- **4-5** Batsmen
- **3-4** Bowlers
- Total = **11 players**

---

## 🗃️ Database Schema

```sql
CREATE TABLE players (
    id              INTEGER PRIMARY KEY AUTOINCREMENT,
    name            TEXT NOT NULL,
    role            TEXT NOT NULL,       -- Batsman | Bowler | All-Rounder | Wicket-Keeper
    batting_avg     REAL DEFAULT 0.0,
    strike_rate     REAL DEFAULT 0.0,
    bowling_avg     REAL DEFAULT 0.0,
    economy         REAL DEFAULT 0.0,
    wickets         INTEGER DEFAULT 0,
    recent_form     REAL DEFAULT 5.0,   -- Scale: 0 to 10
    matches_played  INTEGER DEFAULT 0,
    speciality      TEXT DEFAULT 'None', -- None | Spin | Pace | Swing | Medium
    created_at      TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);
```

---

## 📡 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Dashboard page |
| `GET` | `/players` | Player list (supports `?role=Batsman` filter) |
| `GET/POST` | `/players/add` | Add new player |
| `GET/POST` | `/players/edit/<id>` | Edit player |
| `POST` | `/players/delete/<id>` | Delete player |
| `GET` | `/recommend` | Recommendation page |
| `POST` | `/api/recommend` | Generate XI (JSON API) |
| `GET` | `/api/stats` | Dashboard chart data (JSON API) |

### Example API Request

```bash
curl -X POST http://localhost:5000/api/recommend \
  -H "Content-Type: application/json" \
  -d '{"format": "T20", "pitch": "Pace", "preferred": [1, 3]}'
```

---

## 🎓 Viva Questions & Answers

### Q1: What is the purpose of this system?
**A:** CricVote is a Cricket Player Recommendation System that uses a weighted scoring algorithm to recommend the best Playing XI based on player statistics, recent form, match format, pitch conditions, and user preferences.

### Q2: What tech stack did you use and why?
**A:** 
- **Flask** (Python) — Lightweight web framework, easy to learn, perfect for college projects
- **SQLite** — File-based database, no server setup needed, built into Python
- **HTML/CSS/JS** — Simple frontend, no heavy frameworks
- **Chart.js** — Easy-to-use charting library for visualizations

### Q3: How does the recommendation algorithm work?
**A:** Each player receives a weighted score:
- Recent Form (40%): How well the player has been performing lately
- Career Stats (30%): Normalised career statistics based on role
- Match Conditions (20%): Suitability for the selected format and pitch
- User Preference (10%): Bonus for user-preferred players

The system then picks a balanced XI (1 WK + batsmen + all-rounders + bowlers = 11).

### Q4: Why did you choose these specific weights?
**A:** Recent form gets the highest weight (40%) because current performance is the strongest predictor of short-term success. Career stats (30%) provide reliability. Match conditions (20%) ensure tactical fitness. User preference (10%) allows human override.

### Q5: How does the system handle different match formats?
**A:** For T20, it favours high strike rate batsmen and low economy bowlers. For Tests, it favours high batting averages and experienced bowlers. For ODIs, it takes a balanced approach.

### Q6: What is normalisation and why is it needed?
**A:** Normalisation scales different statistics (batting avg 0-100, wickets 0-500, economy 4-10) to a common 0-10 scale so they can be fairly compared and combined.

### Q7: What database operations does the system support?
**A:** Full CRUD — Create (add players), Read (list/view players), Update (edit stats), Delete (remove players).

### Q8: How would you improve this system?
**A:** Possible improvements include:
- Machine learning for better predictions
- Live data from cricket APIs (Cricbuzz, ESPNcricinfo)
- Player vs specific opponent analysis
- Weather and venue-specific adjustments
- Historical match data integration

### Q9: What is Flask and how does it work?
**A:** Flask is a micro web framework for Python. It uses decorators (`@app.route`) to map URLs to Python functions. It uses Jinja2 for HTML templating and can serve both pages and JSON APIs.

### Q10: How does SQLite differ from MySQL/PostgreSQL?
**A:** SQLite is file-based (stored as `cricvote.db`), requires no server, and is built into Python. It's perfect for small applications. MySQL/PostgreSQL are server-based, better for large-scale production apps with concurrent users.

---

## 📝 Sample Data

The system comes pre-loaded with **20 Indian cricket players** including:
- **Batsmen**: Virat Kohli, Rohit Sharma, Shubman Gill, KL Rahul, Suryakumar Yadav, Shreyas Iyer
- **Wicket-Keepers**: Rishabh Pant, KS Bharat
- **All-Rounders**: Hardik Pandya, Ravindra Jadeja, Axar Patel, Washington Sundar
- **Bowlers**: Jasprit Bumrah, Mohammed Shami, Mohammed Siraj, Kuldeep Yadav, Yuzvendra Chahal, Arshdeep Singh, Prasidh Krishna, R. Ashwin

---

## 📄 License

This project is built for educational purposes as a college project.

---

<div align="center">
  <strong>🏏 Built with ❤️ for Cricket</strong>
</div>

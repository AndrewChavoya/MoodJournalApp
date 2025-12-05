# app.py - Mood Journal (Fully Working Version)
from flask import Flask, render_template, request, redirect, url_for, flash
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'mood-journal-super-secret-key-2025'

# ====================== FIX 1: Make now() work in templates ======================
@app.context_processor
def inject_now():
    return {'now': datetime.now}   # ← NO parentheses! Template uses now()

# ====================== MOOD DATA WITH EMOJI & COLORS ======================
MOODS = {
    "Happy":     {"emoji": "smiling face", "color": "success"},
    "Excited":   {"emoji": "star-struck", "color": "warning"},
    "Calm":      {"emoji": "relieved face", "color": "primary"},
    "Neutral":   {"emoji": "neutral face", "color": "secondary"},
    "Sad":       {"emoji": "crying face", "color": "info"},
    "Stressed":  {"emoji": "anxious face with sweat", "color": "danger"},
    "Anxious":   {"emoji": "fearful face", "color": "dark"},
    "Angry":     {"emoji": "angry face", "color": "danger"},
    "Tired":     {"emoji": "sleeping face", "color": "muted"},
    "Grateful":  {"emoji": "folded hands", "color": "success"},
    "Loved":     {"emoji": "smiling face with hearts", "color": "danger"},
    "Peaceful":  {"emoji": "dove", "color": "light"}
}

# ====================== FIX 2: Make MOODS available in all templates ======================
@app.context_processor
def inject_moods():
    return {'moods': MOODS}

# ====================== STORAGE ======================
mood_entries = []   # List of {'mood': str, 'note': str or None, 'datetime': datetime}

# ====================== ROUTES ======================

@app.route('/')
def index():
    recent = sorted(mood_entries, key=lambda x: x['datetime'], reverse=True)[:10]
    return render_template('index.html', recent_entries=recent)

@app.route('/log', methods=['GET', 'POST'])
def log_mood():
    if request.method == 'POST':
        mood = request.form['mood']
        note = request.form['note'].strip()
        datetime_str = request.form['datetime']

        try:
            entry = {
                'mood': mood,
                'note': note if note else None,
                'datetime': datetime.fromisoformat(datetime_str)
            }
            mood_entries.append(entry)
            flash(f'Mood logged: {MOODS[mood]["emoji"]} {mood}', 'success')
            return redirect(url_for('index'))
        except Exception as e:
            flash('Invalid date or time. Please try again.', 'danger')

    return render_template('log.html')

@app.route('/history')
def history():
    all_entries = sorted(mood_entries, key=lambda x: x['datetime'], reverse=True)
    return render_template('history.html', entries=all_entries)

# ====================== RUN ======================
if __name__ == '__main__':
    app.run(debug=True)
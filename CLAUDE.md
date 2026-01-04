# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Run the development server
python app.py
# Server runs at http://127.0.0.1:5001
```

## Architecture

This is a minimal Twitter clone built with Flask and SQLite.

**app.py** - Flask application with two routes:
- `GET /` - Renders timeline with all tweets
- `POST /tweet` - Creates a new tweet and redirects to home

**database.py** - SQLite database layer:
- `twitter.db` is auto-created on first run
- Single `tweets` table (id, username, content, created_at)
- Functions: `init_db()`, `add_tweet()`, `get_all_tweets()`

**templates/** - Jinja2 templates:
- `base.html` - Base layout
- `index.html` - Home page with tweet form and timeline

**static/style.css** - Twitter-inspired CSS styling

## Key Design Decisions

- No authentication: users post with any username
- Tweets limited to 280 characters (enforced server-side)
- SQLite for simplicity (no external database setup)
- Port 5001 used to avoid macOS AirPlay conflict on port 5000

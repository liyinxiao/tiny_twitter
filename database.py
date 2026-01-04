import sqlite3
from datetime import datetime

DATABASE = 'twitter.db'


def get_db():
    """Get a database connection."""
    conn = sqlite3.connect(DATABASE)
    conn.row_factory = sqlite3.Row
    return conn


def init_db():
    """Initialize the database with the tweets table."""
    conn = get_db()
    conn.execute('''
        CREATE TABLE IF NOT EXISTS tweets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            username TEXT NOT NULL,
            content TEXT NOT NULL,
            created_at TEXT NOT NULL
        )
    ''')
    conn.commit()
    conn.close()


def add_tweet(username, content):
    """Add a new tweet to the database."""
    conn = get_db()
    created_at = datetime.now().isoformat()
    conn.execute(
        'INSERT INTO tweets (username, content, created_at) VALUES (?, ?, ?)',
        (username, content, created_at)
    )
    conn.commit()
    conn.close()


def get_all_tweets():
    """Get all tweets, newest first."""
    conn = get_db()
    tweets = conn.execute(
        'SELECT * FROM tweets ORDER BY created_at DESC'
    ).fetchall()
    conn.close()
    return tweets

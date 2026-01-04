# Tiny Twitter

A minimal Twitter clone built with Python and Flask. Users can post tweets and view a timeline of all tweets.

## Features

- Post tweets with a username (no account required)
- View all tweets in a timeline (newest first)
- 280 character limit per tweet
- Clean, Twitter-inspired design
- Mobile-responsive layout

## Requirements

- Python 3.x

## Installation

1. Clone or download this repository

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Run the application:
   ```bash
   python app.py
   ```

4. Open your browser and visit:
   ```
   http://127.0.0.1:5001
   ```

## Usage

1. Enter your name in the "Your name" field
2. Write your tweet (max 280 characters)
3. Click "Tweet" to post
4. Your tweet appears at the top of the timeline

## Tech Stack

- **Backend:** Flask (Python)
- **Database:** SQLite
- **Frontend:** HTML, CSS, Jinja2 templates

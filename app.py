from flask import Flask, render_template, request, redirect, url_for
from database import init_db, add_tweet, get_all_tweets

app = Flask(__name__)

# Initialize database on startup
init_db()


@app.route('/')
def index():
    """Display the home page with all tweets."""
    tweets = get_all_tweets()
    return render_template('index.html', tweets=tweets)


@app.route('/tweet', methods=['POST'])
def post_tweet():
    """Handle new tweet submission."""
    username = request.form.get('username', '').strip()
    content = request.form.get('content', '').strip()

    if username and content:
        # Limit content to 280 characters
        content = content[:280]
        add_tweet(username, content)

    return redirect(url_for('index'))


if __name__ == '__main__':
    app.run(host='127.0.0.1', port=5001, debug=True)

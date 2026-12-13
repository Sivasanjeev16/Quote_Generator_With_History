from flask import Flask, render_template, flash
import sqlite3
import requests
from datetime import datetime, timezone
from pathlib import Path

app = Flask(__name__)
app.config["SECRET_KEY"] = "change-this-for-production"
app.config["DATABASE"] = str(Path(__file__).with_name("quotes.db"))
API_URL = "https://dummyjson.com/quotes/random"

def get_db():
    db = sqlite3.connect(app.config["DATABASE"])
    db.row_factory = sqlite3.Row
    return db

def init_db():
    with get_db() as db:
        db.execute("""CREATE TABLE IF NOT EXISTS quote_history (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            quote TEXT NOT NULL UNIQUE,
            author TEXT NOT NULL,
            fetched_at TEXT NOT NULL
        )""")

def get_history(limit=10):
    with get_db() as db:
        rows = db.execute(
            "SELECT quote, author, fetched_at FROM quote_history ORDER BY id DESC LIMIT ?",
            (limit,)
        ).fetchall()
    return [dict(row) for row in rows]

def fetch_and_save_quote():
    try:
        response = requests.get(API_URL, timeout=8)
        response.raise_for_status()
        data = response.json()
        quote = data.get("quote")
        author = data.get("author") or "Unknown"
        if not isinstance(quote, str) or not quote.strip():
            return None, "The quote service returned an unexpected response."
        fetched_at = datetime.now(timezone.utc).astimezone().isoformat(timespec="seconds")
        with get_db() as db:
            cursor = db.execute(
                "INSERT OR IGNORE INTO quote_history (quote, author, fetched_at) VALUES (?, ?, ?)",
                (quote.strip(), str(author).strip(), fetched_at)
            )
        return {"quote": quote.strip(), "author": str(author).strip(),
                "fetched_at": fetched_at, "saved": cursor.rowcount == 1}, None
    except requests.RequestException:
        app.logger.warning("Quote API request failed", exc_info=True)
        return None, "Sorry, we couldn't reach the quote service. Please try again."
    except (ValueError, TypeError):
        return None, "Sorry, the quote service returned invalid data. Please try again."
    except sqlite3.Error:
        app.logger.exception("Database error")
        return None, "We couldn't save the quote. Your saved history is still available."

@app.route("/")
def index():
    return render_template("index.html", current_quote=None, history=get_history())

@app.route("/new-quote", methods=["POST"])
def new_quote():
    quote, error = fetch_and_save_quote()
    if quote:
        if quote["saved"]:
            flash("A new quote was fetched and saved!", "success")
        else:
            flash("This quote is already in your history; it was not saved twice.", "info")
        return render_template("index.html", current_quote=quote, history=get_history())
    flash(error or "Something went wrong. Please try again.", "error")
    return render_template("index.html", current_quote=None, history=get_history()), 200

@app.route("/health")
def health():
    return {"status": "ok"}

init_db()
if __name__ == "__main__":
    app.run(debug=True, host="127.0.0.1", port=5000)

"""Small notes service used as the shift-left demo target.

Kept clean on main so the PR gate passes. The demo plants a flaw in a PR
(docs/shift-left-demo.md) to show the gate turning red.
"""
import sqlite3

from flask import Flask, request
from markupsafe import escape

app = Flask(__name__)
DB_PATH = "notes.db"


def _db():
    db = sqlite3.connect(DB_PATH)
    db.execute("CREATE TABLE IF NOT EXISTS notes (owner TEXT, body TEXT)")
    return db


@app.route("/healthz")
def healthz():
    return "ok"


@app.route("/hello")
def hello():
    return "<h1>Hello " + str(escape(request.args.get("name", ""))) + "</h1>"


@app.route("/notes")
def notes():
    owner = request.args.get("owner", "")
    rows = _db().execute("SELECT body FROM notes WHERE owner = ?", (owner,)).fetchall()
    return {"notes": [r[0] for r in rows]}


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)

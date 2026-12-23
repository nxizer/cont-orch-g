import os
import sqlite3
from contextlib import closing
from pathlib import Path

from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
polls = [
    ("Кошки", "Собаки"),
    ("Чай", "Кофе"),
    ("Арбуз", "Дыня"),
    ("Пицца", "Бургер"),
    ("День", "Ночь"),
]

data = Path(os.getenv("DATA_DIR", app.instance_path))
data.mkdir(parents=True, exist_ok=True)
db_path = data / "votes.db"
with closing(sqlite3.connect(db_path)) as db:
    db.execute("CREATE TABLE IF NOT EXISTS votes (name TEXT PRIMARY KEY, count INTEGER NOT NULL)")


@app.route("/", methods=["GET", "POST"])
def poll():
    index = request.args.get("q", 0, type=int)
    if not 0 <= index < len(polls):
        abort(404)
    pair = polls[index]
    with closing(sqlite3.connect(db_path)) as db:
        if request.method == "POST":
            choice = request.form.get("choice")
            if choice not in pair:
                abort(400)
            db.execute("INSERT INTO votes VALUES (?, 1) ON CONFLICT(name) DO UPDATE SET count = count + 1", (choice,))
            db.commit()
            return redirect(url_for("poll", q=index, voted=choice), code=303)
        counts = dict(db.execute("SELECT name, count FROM votes WHERE name IN (?, ?)", pair))

    total = sum(counts.values())
    left = round(100 * counts.get(pair[0], 0) / total) if total else 0
    voted = request.args.get("voted")
    return render_template("index.html", pair=pair, index=index, size=len(polls),
                           voted=voted if voted in counts else None, total=total,
                           percent=(left, 100 - left))


if __name__ == "__main__":
    app.run()

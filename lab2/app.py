import os

import psycopg
from flask import Flask, abort, redirect, render_template, request, url_for

app = Flask(__name__)
polls = [
    ("Кошки", "Собаки"),
    ("Чай", "Кофе"),
    ("Арбуз", "Дыня"),
    ("Пицца", "Бургер"),
    ("День", "Ночь"),
]


def connect():
    return psycopg.connect(
        host=os.environ["DB_HOST"],
        dbname=os.environ["POSTGRES_DB"],
        user=os.environ["POSTGRES_USER"],
        password=os.environ["POSTGRES_PASSWORD"],
    )


@app.cli.command("init-db")
def init_db():
    with connect() as db:
        db.execute("CREATE TABLE IF NOT EXISTS votes (name TEXT PRIMARY KEY, count INTEGER NOT NULL)")


@app.route("/", methods=["GET", "POST"])
def poll():
    index = request.args.get("q", 0, type=int)
    if not 0 <= index < len(polls):
        abort(404)
    pair = polls[index]
    with connect() as db:
        if request.method == "POST":
            choice = request.form.get("choice")
            if choice not in pair:
                abort(400)
            db.execute(
                "INSERT INTO votes (name, count) VALUES (%s, 1) "
                "ON CONFLICT (name) DO UPDATE SET count = votes.count + 1",
                (choice,),
            )
            return redirect(url_for("poll", q=index, voted=choice), code=303)
        counts = dict(db.execute("SELECT name, count FROM votes WHERE name IN (%s, %s)", pair))

    total = sum(counts.values())
    left = round(100 * counts.get(pair[0], 0) / total) if total else 0
    voted = request.args.get("voted")
    return render_template("index.html", pair=pair, index=index, size=len(polls),
                           voted=voted if voted in counts else None, total=total,
                           percent=(left, 100 - left))

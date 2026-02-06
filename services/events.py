from flask import Blueprint, render_template, request, session
from utils.db import get_db

events_bp = Blueprint("events", __name__, url_prefix="/events")

@events_bp.route("/", methods=["GET", "POST"])
def events():
    db = get_db()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            INSERT INTO jobs (alumni, title, description)
            VALUES (?,?,?)
        """, (
            session["user"],
            request.form["title"],
            request.form["description"]
        ))
        db.commit()

    jobs = cur.execute("SELECT * FROM jobs").fetchall()
    db.close()
    return render_template("events/events.html", jobs=jobs)

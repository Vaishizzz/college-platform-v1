from flask import Blueprint, render_template, request, session
from utils.db import get_db

lost_found_bp = Blueprint("lost_found", __name__, url_prefix="/lost_found")

@lost_found_bp.route("/", methods=["GET", "POST"])
def lost_found():
    db = get_db()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            INSERT INTO lost_found (username, item, description)
            VALUES (?,?,?)
        """, (
            session["user"],
            request.form["item"],
            request.form["description"]
        ))
        db.commit()

    items = cur.execute("SELECT * FROM lost_found").fetchall()
    db.close()
    return render_template("lost_found/lost_found.html", items=items)

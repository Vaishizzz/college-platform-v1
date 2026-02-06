from flask import Blueprint, render_template, request, session
from utils.db import get_db

complaints_bp = Blueprint("complaints", __name__, url_prefix="/complaints")

@complaints_bp.route("/", methods=["GET", "POST"])
def complaints():
    db = get_db()
    cur = db.cursor()

    if request.method == "POST":
        cur.execute("""
            INSERT INTO complaints (username, complaint, status)
            VALUES (?,?,?)
        """, (
            session["user"],
            request.form["complaint"],
            "open"
        ))
        db.commit()

    all_complaints = cur.execute("SELECT * FROM complaints").fetchall()
    db.close()
    return render_template("complaints/complaints.html", complaints=all_complaints)

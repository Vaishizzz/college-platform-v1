from flask import Blueprint, jsonify, session, redirect
from utils.db import get_db

logs_bp = Blueprint("logs", __name__, url_prefix="/admin/logs")

@logs_bp.route("/")
def logs():
    if session.get("role") != "admin":
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("SELECT * FROM logs ORDER BY created_at DESC LIMIT 50")
    data = cur.fetchall()
    db.close()

    return jsonify(data)

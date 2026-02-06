from flask import Blueprint, jsonify, session, redirect
from utils.db import get_db

analytics_bp = Blueprint("analytics", __name__, url_prefix="/admin/analytics")

@analytics_bp.route("/summary")
def summary():
    if session.get("role") != "admin":
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT role, COUNT(*) count FROM users GROUP BY role")
    data = cur.fetchall()

    db.close()
    return jsonify(data)

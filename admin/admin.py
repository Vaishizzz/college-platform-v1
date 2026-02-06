from flask import Blueprint, render_template, session, redirect
from utils.db import get_db

admin_bp = Blueprint("admin", __name__, url_prefix="/admin")

@admin_bp.route("/")
def admin_dashboard():
    if "user_id" not in session or session.get("role") != "admin":
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("SELECT COUNT(*) AS total_users FROM users")
    users = cur.fetchone()["total_users"]

    cur.execute("SELECT COUNT(*) AS total_posts FROM posts")
    posts = cur.fetchone()["total_posts"]

    cur.execute("SELECT COUNT(*) AS total_items FROM marketplace")
    items = cur.fetchone()["total_items"]

    db.close()

    return render_template(
        "dashboard/admin.html",
        users=users,
        posts=posts,
        items=items
    )

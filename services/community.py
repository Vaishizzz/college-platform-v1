from flask import Blueprint, render_template, request, session, jsonify, redirect
from utils.db import get_db
from utils.logger import log_action

community_bp = Blueprint("community", __name__, url_prefix="/community")

@community_bp.route("/", methods=["GET"])
def community():
    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""
        SELECT p.*, u.username
        FROM posts p
        JOIN users u ON p.user_id = u.id
        ORDER BY p.created_at DESC
    """)
    posts = cur.fetchall()
    cur.close()
    db.close()

    return render_template("community/community.html", posts=posts)

@community_bp.route("/post", methods=["POST"])
def add_post():
    if "user_id" not in session:
        return jsonify({"error": "Unauthorized"}), 401

    content = request.form.get("content", "").strip()
    if not content:
        return jsonify({"error": "Empty post"}), 400

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("INSERT INTO posts (user_id, content) VALUES (%s, %s)", (session["user_id"], content))
    db.commit()
    post_id = cur.lastrowid

    cur.execute("""
        SELECT p.*, u.username
        FROM posts p
        JOIN users u ON p.user_id = u.id
        WHERE p.id = %s
    """, (post_id,))
    post = cur.fetchone()
    cur.close()
    db.close()

    log_action(session["user_id"], "Created a community post")

    return jsonify(post)

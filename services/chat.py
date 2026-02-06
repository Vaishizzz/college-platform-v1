from flask import Blueprint, render_template, request, session, jsonify, redirect
from utils.db import get_db
from utils.logger import log_action

chat_bp = Blueprint("chat", __name__)

# ---------------- CHAT PAGE ----------------
@chat_bp.route("/chat")
def chat():
    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)

    # Fetch all other users except current user
    cur.execute("""
        SELECT id, username 
        FROM users 
        WHERE id != %s
    """, (session["user_id"],))

    users = cur.fetchall()
    db.close()

    return render_template("chat/chat.html", users=users)


# ---------------- SEND MESSAGE ----------------
@chat_bp.route("/chat/send", methods=["POST"])
def send_message():
    if "user_id" not in session:
        return redirect("/login")

    sender_id = session["user_id"]
    receiver_id = request.form["receiver_id"]
    message = request.form["message"]

    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO messages (sender_id, receiver_id, message) VALUES (%s,%s,%s)",
        (sender_id, receiver_id, message)
    )
    db.commit()
    db.close()

    log_action(sender_id, f"Sent message to user {receiver_id}")
    return jsonify({"status": "sent"})


# ---------------- FETCH CHAT HISTORY ----------------
@chat_bp.route("/chat/history/<int:other_id>")
def chat_history(other_id):
    if "user_id" not in session:
        return redirect("/login")

    user_id = session["user_id"]

    db = get_db()
    cur = db.cursor(dictionary=True)
    cur.execute("""
        SELECT * FROM messages
        WHERE (sender_id=%s AND receiver_id=%s)
           OR (sender_id=%s AND receiver_id=%s)
        ORDER BY created_at ASC
    """, (user_id, other_id, other_id, user_id))

    messages = cur.fetchall()
    db.close()

    return jsonify(messages)

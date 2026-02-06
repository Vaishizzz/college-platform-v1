from flask import Blueprint, render_template, request, session, redirect
from utils.db import get_db

marketplace_bp = Blueprint("marketplace", __name__, url_prefix="/marketplace")


@marketplace_bp.route("/", methods=["GET"])
def marketplace():
    if "user_id" not in session:
        return redirect("/login")

    db = get_db()
    cur = db.cursor(dictionary=True)

    cur.execute("""
    SELECT m.id, m.title, m.price, m.file,
           m.user_id,
           u.username
    FROM marketplace m
    JOIN users u ON m.user_id = u.id
    ORDER BY m.created_at DESC
    """)
    items = cur.fetchall()

    db.close()

    return render_template(
        "marketplace/marketplace.html",
        items=items
    )
@marketplace_bp.route("/add", methods=["POST"])
def add_item():
    if "user_id" not in session:
        return redirect("/login")

    title = request.form.get("title")
    price = request.form.get("price")

    file = request.files.get("file")
    filename = None

    if file and file.filename:
        from werkzeug.utils import secure_filename
        import os

        UPLOAD_FOLDER = "static/uploads/marketplace"
        os.makedirs(UPLOAD_FOLDER, exist_ok=True)

        filename = secure_filename(file.filename)
        file.save(os.path.join(UPLOAD_FOLDER, filename))

    db = get_db()
    cur = db.cursor()
    cur.execute("""
        INSERT INTO marketplace (user_id, title, price, file)
        VALUES (%s, %s, %s, %s)
    """, (session["user_id"], title, price, filename))
    db.commit()
    db.close()

    return redirect("/marketplace")

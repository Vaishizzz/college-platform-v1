from flask import Blueprint, render_template, request, flash
from utils.db import get_db
import hashlib

reset_bp = Blueprint("reset", __name__)

@reset_bp.route("/forgot-password", methods=["GET","POST"])
def forgot_password():
    if request.method == "POST":
        webmail = request.form["webmail"]
        new_password = request.form["password"]

        hashed = hashlib.sha256(new_password.encode()).hexdigest()

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "UPDATE users SET password=%s WHERE webmail=%s",
            (hashed, webmail)
        )
        db.commit()
        db.close()

        flash("Password reset successful")
    
    return render_template("auth/forgot_password.html")

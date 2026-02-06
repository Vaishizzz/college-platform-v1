'''
from flask import Blueprint, render_template, request, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from utils.db import get_db
from utils.validity import determine_role

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/", methods=["GET", "POST"])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor(dictionary=True)

        # 🔑 Fetch FULL user (including id)
        cur.execute(
            "SELECT id, username, password, role FROM users WHERE username=%s",
            (username,)
        )
        user = cur.fetchone()
        db.close()

        if user and check_password_hash(user["password"], password):
            # ✅ SESSION FIX
            session["user_id"] = user["id"]
            session["user"] = user["username"]
            session["role"] = user["role"]

             if user["role"] == "admin":
                return redirect("/admin/")
            elif user["role"] == "faculty":
                return redirect("/dashboard/faculty")
        else:   
                return redirect("/dashboard/student")     
    flash("Invalid login")

    return render_template("auth/login.html")

'''
from flask import Blueprint, render_template, request, redirect, session, flash
from werkzeug.security import generate_password_hash, check_password_hash
from utils.db import get_db
from utils.validity import determine_role

auth_bp = Blueprint("auth", __name__)

@auth_bp.route("/", methods=["GET", "POST"])
@auth_bp.route("/login", methods=["GET", "POST"])
def login():
    if request.method == "POST":
        username = request.form["username"]
        password = request.form["password"]

        db = get_db()
        cur = db.cursor(dictionary=True)

        cur.execute(
            "SELECT id, username, password, role FROM users WHERE username=%s",
            (username,)
        )
        user = cur.fetchone()
        db.close()

        # ✅ LOGIN SUCCESS
        if user and check_password_hash(user["password"], password):
            session["user_id"] = user["id"]
            session["user"] = user["username"]
            session["role"] = user["role"]

            # ✅ ROLE BASED REDIRECT
            if user["role"] == "admin":
                return redirect("/admin/")
            elif user["role"] == "faculty":
                return redirect("/dashboard/faculty")
            else:
                return redirect("/dashboard/student")

        # ❌ LOGIN FAILED
        flash("Invalid login")
        return redirect("/login")

    return render_template("auth/login.html")

@auth_bp.route("/signup", methods=["GET", "POST"])
def signup():
    if request.method == "POST":
        username = request.form["username"]
        webmail = request.form["webmail"]
        password = generate_password_hash(request.form["password"])
        role = determine_role(username)

        db = get_db()
        cur = db.cursor()
        cur.execute(
            "INSERT INTO users (username, webmail, password, role) VALUES (%s,%s,%s,%s)",
            (username, webmail, password, role)
        )
        db.commit()
        db.close()

        flash("Signup successful!")
        return redirect("/login")

    return render_template("auth/signup.html")


@auth_bp.route("/logout")
def logout():
    session.clear()
    return redirect("/login")

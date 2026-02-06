from flask import Blueprint, render_template, session, redirect
#from utils.points import get_points
#from utils.badges import get_badge
#from flask import render_template

dashboard_bp = Blueprint("dashboard", __name__)

@dashboard_bp.route("/dashboard")

@dashboard_bp.route("/courses")
def courses():
    return render_template("dashboard/student.html")

@dashboard_bp.route("/events")
def events():
    return render_template("dashboard/student.html")

def dashboard():
    if "user" not in session:
        return redirect("/login")

    #points = get_points(session["user"])
    #badge = get_badge(points)
    role = session["role"]

    if role == "student":
        return render_template("dashboard/student.html")

    if role == "faculty":
        return render_template("dashboard/faculty.html")

    if role == "alumni":
        return render_template("dashboard/alumni.html")

    if role == "admin":
        return render_template("dashboard/admin.html")

    return redirect("/login")

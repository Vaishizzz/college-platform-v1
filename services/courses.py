from flask import Blueprint, render_template, request, session, redirect
from utils.db import get_db
#from utils.points import add_points


courses_bp = Blueprint("courses", __name__, url_prefix="/courses")

@courses_bp.route("/", methods=["GET", "POST"])
def courses():
    db = get_db()
    cur = db.cursor()

    # Faculty can add course
    if request.method == "POST" and session.get("role") == "faculty":
        cur.execute("""
            INSERT INTO courses (name, faculty, dept)
            VALUES (?,?,?)
        """, (
            request.form["name"],
            session["user"],
            request.form["dept"]
        ))
        db.commit()

    courses = cur.execute("SELECT * FROM courses").fetchall()
    db.close()

    return render_template("courses/courses.html", courses=courses)

@courses_bp.route("/enroll/<int:course_id>")
def enroll(course_id):
    db = get_db()
    cur = db.cursor()
    cur.execute("""
        INSERT INTO enrollments (course_id, username)
        VALUES (?,?)
    """, (course_id, session["user"]))
    #add_points(session["user"], 10)

    db.commit()
    db.close()
    return redirect("/courses")

from flask import Flask, render_template
from config import SECRET_KEY

from auth.auth import auth_bp
from dashboard.dashboard import dashboard_bp
from services.community import community_bp
from services.marketplace import marketplace_bp
from services.chat import chat_bp

from admin import admin_bp, logs_bp, analytics_bp, approvals_bp

app = Flask(__name__)
app.secret_key = SECRET_KEY

# Core blueprints
app.register_blueprint(auth_bp)
app.register_blueprint(dashboard_bp)
app.register_blueprint(community_bp)
app.register_blueprint(marketplace_bp)
app.register_blueprint(chat_bp)

# Admin blueprints
app.register_blueprint(admin_bp)
app.register_blueprint(logs_bp)
app.register_blueprint(analytics_bp)
app.register_blueprint(approvals_bp)

# Dashboards
@app.route("/dashboard/student")
def student_dashboard():
    return render_template("dashboard/student.html")

@app.route("/dashboard/faculty")
def faculty_dashboard():
    return render_template("dashboard/faculty.html")

'''@app.route("/dashboard/alumni")
def alumni_dashboard():
    return render_template("dashboard/alumni.html")'''

if __name__ == "__main__":
    app.run(debug=True)

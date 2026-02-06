import datetime

def determine_role(username):
    if username.lower() == "admin":
        return "admin"

    if username.startswith("EMP"):
        return "faculty"

    if username.startswith(("10", "20", "30")):
        return "student"

    return "alumni"

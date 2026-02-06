import mysql.connector
from config import MYSQL_CONFIG

def get_db():
    return mysql.connector.connect(**MYSQL_CONFIG)

def abort(code):
    raise NotImplementedError

def require_role(session, allowed):
    if session.get("role") not in allowed:
        abort(403)

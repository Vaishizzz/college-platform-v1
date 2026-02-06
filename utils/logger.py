from utils.db import get_db

def log_action(user_id, action):
    db = get_db()
    cur = db.cursor()
    cur.execute(
        "INSERT INTO logs (user_id, action) VALUES (%s,%s)",
        (user_id, action)
    )
    db.commit()
    db.close()

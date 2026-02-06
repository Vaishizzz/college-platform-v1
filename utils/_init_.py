from utils.db import get_db

db = get_db()
cur = db.cursor()

cur.execute("""
CREATE TABLE IF NOT EXISTS users (
    username VARCHAR(50) PRIMARY KEY,
    email VARCHAR(100),
    password VARCHAR(255),
    role VARCHAR(20)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS points (
    username VARCHAR(50) PRIMARY KEY,
    points INT DEFAULT 0
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS community_posts (
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(50),
    content TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS marketplace (
    id INT AUTO_INCREMENT PRIMARY KEY,
    owner VARCHAR(50),
    title VARCHAR(100),
    description TEXT,
    type VARCHAR(20),
    status VARCHAR(20)
)
""")

cur.execute("""
CREATE TABLE IF NOT EXISTS messages (
    id INT AUTO_INCREMENT PRIMARY KEY,
    sender VARCHAR(50),
    receiver VARCHAR(50),
    message TEXT,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
)
""")

db.commit()
db.close()

print("✅ Database initialized")

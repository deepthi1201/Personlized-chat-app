
import sqlite3

def init_db():
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("""CREATE TABLE IF NOT EXISTS users (
                    username TEXT PRIMARY KEY,
                    name TEXT,
                    favorite_topic TEXT
                )""")
    conn.commit()
    conn.close()

def get_context(username):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("SELECT name, favorite_topic FROM users WHERE username = ?", (username,))
    row = c.fetchone()
    conn.close()
    if row:
        return {"name": row[0], "favorite_topic": row[1]}
    return {}

def update_context(username, name=None, topic=None):
    conn = sqlite3.connect("database.db")
    c = conn.cursor()
    c.execute("INSERT OR REPLACE INTO users (username, name, favorite_topic) VALUES (?, ?, ?)", 
              (username, name or "", topic or ""))
    conn.commit()
    conn.close()

import sqlite3
from config import DATABASE

def init_db():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute("""
    CREATE TABLE IF NOT EXISTS history (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        article TEXT,
        summary TEXT,
        translated TEXT,
        sentiment TEXT,
        category TEXT,
        keywords TEXT
    )
    """)

    conn.commit()
    conn.close()


def save_to_db(article, summary, translated, sentiment, category, keywords):
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()

    c.execute("""
    INSERT INTO history (article, summary, translated, sentiment, category, keywords)
    VALUES (?, ?, ?, ?, ?, ?)
    """, (article, summary, translated, sentiment, category, keywords))

    conn.commit()
    conn.close()


def get_history():
    conn = sqlite3.connect(DATABASE)
    c = conn.cursor()
    c.execute("SELECT * FROM history ORDER BY id DESC")
    data = c.fetchall()
    conn.close()
    return data
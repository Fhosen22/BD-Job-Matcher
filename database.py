import sqlite3

def init_db():
    conn = sqlite3.connect('jobs.db')
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS jobs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT,
            description TEXT,
            link TEXT UNIQUE,
            category TEXT
        )
    ''')
    conn.commit()
    conn.close()

def save_job(title, desc, link):
    try:
        conn = sqlite3.connect('jobs.db')
        cursor = conn.cursor()
        cursor.execute('INSERT OR IGNORE INTO jobs (title, description, link) VALUES (?, ?, ?)', (title, desc, link))
        conn.commit()
        conn.close()
    except:
        pass

def get_all_jobs():
    conn = sqlite3.connect('jobs.db')
    cursor = conn.cursor()
    cursor.execute('SELECT title, description, link FROM jobs')
    rows = cursor.fetchall()
    conn.close()
    return [{"title": r[0], "desc": r[1], "link": r[2]} for r in rows]
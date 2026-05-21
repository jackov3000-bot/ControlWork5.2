import sqlite3
from datetime import datetime
import os

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
db_path = os.path.join(BASE_DIR, 'db.sqlite3')

conn = sqlite3.connect(db_path)
cur = conn.cursor()
# Ensure table exists
cur.execute("CREATE TABLE IF NOT EXISTS django_migrations (id integer PRIMARY KEY, app varchar(255) NOT NULL, name varchar(255) NOT NULL, applied datetime NOT NULL)")
# Check if entry exists
cur.execute("SELECT 1 FROM django_migrations WHERE app=? AND name=?", ('user','0001_initial'))
if cur.fetchone():
    print('user.0001_initial already recorded')
else:
    now = datetime.now().isoformat(' ')
    cur.execute("INSERT INTO django_migrations (app, name, applied) VALUES (?,?,?)", ('user','0001_initial', now))
    conn.commit()
    print('Inserted user.0001_initial into django_migrations')
conn.close()

import sqlite3

conn = sqlite3.connect('database.db', check_same_thread=False)

sql = conn.cursor()

sql.execute('CREATE TABLE IF NOT EXISTS users (user_id INTEGER, user_name TEXT, user_number TEXT, loc_latitude TEXT, loc_longitude TEXT);')
sql.execute('CREATE TABLE IF NOT EXISTS language (user_id INTEGER, user_language TEXT);')

def register(user_id, user_name, user_number, loc_latitude, loc_longitude):
    sql.execute('INSERT INTO users VALUES (?, ?, ?, ?,  ?);',(user_id, user_name, user_number, loc_latitude, loc_longitude))
    conn.commit()

def get_name(user_id):
    name = sql.execute('SELECT user_name FROM users WHERE user_id = ?;', (user_id,)).fetchone()
    if name:
        return name[0]
    return

def check_user(user_id):
    if sql.execute('SELECT * FROM users WHERE user_id = ?;', (user_id,)).fetchone():
        return True
    else:
        return False

def choose_language(user_id, user_language):
    sql.execute('INSERT INTO language VALUES (?, ?);', (user_id, user_language))
    conn.commit()

def check_language(user_id):
    language = sql.execute('SELECT user_language FROM language WHERE user_id = ?;', (user_id,)).fetchone()
    if language:
        return language[0]
    return
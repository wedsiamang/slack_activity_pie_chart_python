import sqlite3
import traceback

DB_NAME="graphdia.db"
def init_db(DB_NAME = "graphdia.db"):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()

    c.execute('''
        CREATE TABLE IF NOT EXISTS users (
        ID INTEGER PRIMARY KEY AUTOINCREMENT,
        user TEXT ,
        slack_id text unique,
        settings_json text
        )
        ''')
    c.execute('''
        CREATE TABLE IF NOT EXISTS posts (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        user_id INTEGER NOT NULL unique,
        date text not null unique,
        data_json text,
        image text,
        updated_at text,
        unique(user_id,date)
        )
        ''')
    conn.close()

def add_user(user_name,slack_id,settings):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            c.execute(
            "Insert or ignore into users (user,slack_id,settings_json) values (?,?,?)",(user_name,slack_id,settings,)
          #  "Insert into users (slack_id) Values (?) ",(slack_id,)
            )
    except Exception as e:
        print(traceback.print_exc())
    finally:
        conn.close()

def find_id(get_user_id):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            c.execute(
                "Select ID From users where slack_id = ?",(get_user_id,)
            )
        row = c.fetchone()
        return row[0]

    except Exception as e:
        print(traceback.print_exc())
    finally:
        conn.close()

def add_posts(get_user_id,today,activity):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            print(get_user_id,today,activity)
            c.execute(
                """Insert into posts (user_id,date,data_json) 
                values (?,?,?)
                on conflict(user_id,date) do update set 
                data_json = excluded.data_json

            """,
            (get_user_id,today,activity))
    except Exception as e:
        print(traceback.print_exc())
    finally:
        conn.close()














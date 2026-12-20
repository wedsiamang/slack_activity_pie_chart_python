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
        user_id INTEGER NOT NULL ,
        date text not null ,
        subject text,
        start_time text,
        end_time text,
        duration text,
        data_json text,
        image text,
        created_at text DEFAULT CURRENT_TIMESTAMP,
        updated_at text)
        ''')
    conn.close()

def add_user(user_name,slack_id,settings):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            c.execute(
            "Insert or ignore into users (user,slack_id,settings_json) values (?,?,?)",
            (user_name,slack_id,settings,)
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

def  add_posts(user_id,date,subject,start_time,end_time,total_minutes):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            c.execute(
            "Insert  into posts (user_id,date,subject,start_time,end_time,duration) values (?,?,?,?,?,?)",
                (user_id,date,subject,start_time,end_time,total_minutes,
                ))
    except Exception as e:
            print(traceback.print_exc())
    finally:
        conn.close()

def find_todays_study(user_id,date):
    conn = sqlite3.connect(DB_NAME)
    c = conn.cursor()
    try:
        with conn:
            c.execute(
                "Select subject,start_time,end_time From posts where user_id = ? AND date = ? order by start_time",(user_id,date)
            )
            rows = c.fetchall()
            print(date)
            return rows

    # except Exception as e:
    #     print(traceback.print_exc())
    finally:
       conn.close()












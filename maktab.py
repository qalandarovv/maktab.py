import sqlite3 as sq

with sq.connect("maktab.db") as con:
    cur = con.cursor()


    cur.execute("""CREATE TABLE IF NOT EXISTS oquvchilar (
        id INTEGER PRIMARY KEY,
        ism TEXT NOT NULL,
        familiya TEXT NOT NULL,
        sinf TEXT NOT NULL,
        tugilgan_yil INTEGER,
        telefon TEXT
    )""")

    cur.execute("""CREATE TABLE IF NOT EXISTS fanlar (
        id INTEGER PRIMARY KEY,
        nomi TEXT NOT NULL UNIQUE,
        oqituvchi TEXT NOT NULL,
        haftalik_soat INTEGER
    )""")
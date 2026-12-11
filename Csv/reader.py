import csv 
import sqlite3

connect = sqlite3.connect("csv.db")
cursor = connect.cursor()

cursor.execute("""

    CREATE TABLE IF NOT EXISTS csv (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT,
    email TEXT
    )
""")
with open("info.csv","r") as file:
    reader = csv.DictReader(file)


    for i in reader:
        cursor.execute(
    "INSERT INTO csv (name, email) VALUES (?, ?)",
    (i["name"], i["email"])
)
        # print(i["name"],i["email"])   

connect.commit()


cursor.execute("""
    Select * From csv

""")


infos = cursor.fetchall()

for info in infos:
    print(info)


connect.close()
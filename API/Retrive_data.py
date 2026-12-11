import requests
import sqlite3

connect = sqlite3.connect("book.db")
cursor = connect.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS books (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    title TEXT,
    author TEXT,
    publish_year INTEGER,
    UNIQUE(title, author, publish_year)
)
""")




url = "https://openlibrary.org/search.json"
params = {
    "q": "python programming",
    "limit": 5
}

response= requests.get(url,params=params)
response.raise_for_status()
data = response.json()




for dcs in data.get("docs",[]):
    title = dcs.get("title","no title")
    authors = ",".join(dcs.get("author_name",[]))
    publish_year = dcs.get("first_publish_year")
    cursor.execute("""
INSERT OR IGNORE INTO books (title, author, publish_year)
VALUES (?, ?, ?)
""", (title, authors, publish_year))


connect.commit()

cursor.execute("SELECT * FROM books")
records = cursor.fetchall()

for record in records:
    print(record)
connect.close()
    
# print(f"Title: {title}")
# print(f"Authors: {authors} | First Published: {publish_year}")

import sqlite3

conn = sqlite3.connect("contacts.db")
cur = conn.cursor()
cur.execute("CREATE TABLE IF NOT EXISTS contacts (name TEXT, phone TEXT)")
cur.execute("INSERT INTO contacts VALUES ('Ravi', '9876543210')")
conn.commit()
cur.execute("SELECT * FROM contacts")
print(cur.fetchall())

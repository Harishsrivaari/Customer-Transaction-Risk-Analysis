import sqlite3

# Connect to the database
conn = sqlite3.connect("../SQL/transactions.db")

cursor = conn.cursor()

# Show all tables
cursor.execute("SELECT name FROM sqlite_master WHERE type='table';")

tables = cursor.fetchall()

print("Tables in the database:")
for table in tables:
    print(table[0])

conn.close()
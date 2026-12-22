import sqlite3

print(sqlite3.sqlite_version)

connection = sqlite3.connect('store_transaction.db')

cursor = connection.cursor()

command_1 = """CREATE TABLE IF NOT EXISTS
stores(store_id INTEGER PRIMARY KEY,location TEXT)
"""

cursor.execute(command_1)

command_2 = """CREATE TABLE IF NOT EXISTS
purchases(purchase_id INTEGER PRIMARY KEY,store_id INTEGER,total_cost INTEGER,
FOREIGN KEY(store_id) REFERENCES stores(store_id))
"""

cursor.execute(command_2)

cursor.execute("INSERT INTO stores VALUES (21, 'KOLKATA')")
cursor.execute("INSERT INTO stores VALUES (95, 'KALYANI')")
cursor.execute("INSERT INTO stores VALUES (64, 'NAIHATI')")

cursor.execute("INSERT INTO purchases VALUES (54, 21 , 15.49)")
cursor.execute("INSERT INTO purchases VALUES (23, 64 , 21.12)")

cursor.execute("SELECT * FROM purchases")

results_1 = cursor.fetchall()
print(results_1)

cursor.execute("UPDATE purchases SET total_cost = 3.67 WHERE purchase_id = 54")

cursor.execute("DELETE FROM purchases WHERE purchase_id = 23")

result_2 = cursor.fetchall()
print(result_2)

cursor.close()
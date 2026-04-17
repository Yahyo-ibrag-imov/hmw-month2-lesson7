



import sqlite3

conn = sqlite3.connect("products.db")
cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS products (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    price INTEGER NOT NULL
)
""")

cursor.execute("DELETE FROM products")

cursor.executemany("""
INSERT INTO products (name, price) VALUES (?, ?)
""", [
    ('Телефон', 800),
    ('Наушники', 300),
    ('Ноутбук', 1200),
    ('Мышка', 200),
    ('Клавиатура', 600)
])

conn.commit()

print("Все товары:")
for row in cursor.execute("SELECT * FROM products"):
    print(row)

print("\nЦена > 500:")
for row in cursor.execute("SELECT * FROM products WHERE price > 500"):
    print(row)

print("\nТолько name и price:")
for row in cursor.execute("SELECT name, price FROM products"):
    print(row)

cursor.execute("DELETE FROM products WHERE id = 2")
conn.commit()

print("\nПосле удаления:")
for row in cursor.execute("SELECT * FROM products"):
    print(row)

conn.close()

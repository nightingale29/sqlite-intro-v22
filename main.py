import sqlite3
from pathlib import Path
 
folder = Path(__file__).resolve().parent
con = sqlite3.connect(folder / "app.db")
 
con.execute("""
CREATE TABLE IF NOT EXISTS olympiads (
    id INTEGER PRIMARY KEY,
    name TEXT,
    category TEXT,
    value INTEGER
)
""")
 
data = [
    ("Математический марафон", "Математика", 5),
    ("Числовой квест", "Математика", 7),
    ("Геометрический турнир", "Математика", 8),
    ("Алгебраический бой", "Математика", 10),
    ("Лига логики", "Математика", 11),
    ("Физика вокруг нас", "Физика", 6),
    ("Юный физик", "Физика", 9),
    ("Кубок информатики", "Информатика", 8),
    ("Код будущего", "Информатика", 10),
    ("Химический эксперимент", "Химия", 11),
]
 
count = con.execute("SELECT COUNT(*) FROM olympiads").fetchone()[0]
if count == 0:
    con.executemany(
        "INSERT INTO olympiads (name, category, value) VALUES (?, ?, ?)",
        data
    )
    con.commit()
 
print("Все записи:")
for row in con.execute("SELECT * FROM olympiads ORDER BY id").fetchall():
    print(row)
 
chosen_category = "Математика"
print("\nКатегория «Математика»:")
for row in con.execute(
    "SELECT * FROM olympiads WHERE category = ?", (chosen_category,)
).fetchall():
    print(row)
 
limit = 8
print("\nФильтр: класс больше 8:")
for row in con.execute(
    "SELECT * FROM olympiads WHERE value > ?", (limit,)
).fetchall():
    print(row)
 
print("\nСортировка по классу (ASC):")
for row in con.execute(
    "SELECT * FROM olympiads ORDER BY value ASC, id ASC"
).fetchall():
    print(row)
 
record_id = 3
new_value = 9
con.execute(
    "UPDATE olympiads SET value = ? WHERE id = ?", (new_value, record_id)
)
con.commit()
print("\nПосле изменения:")
print(con.execute(   "SELECT * FROM olympiads WHERE id = ?", (record_id,)
).fetchone())
 
record_id = 6
con.execute("DELETE FROM olympiads WHERE id = ?", (record_id,))
con.commit()
print("\nПосле удаления:")
for row in con.execute("SELECT * FROM olympiads ORDER BY id"):
    print(row)
 
con.close()
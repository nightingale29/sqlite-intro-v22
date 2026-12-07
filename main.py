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
# Введение в SQLite: вариант 22
 
**Тема:** школьные олимпиады
**Таблица:** olympiads
 
## Поля
- id — номер записи (INTEGER PRIMARY KEY);
- name — название олимпиады;
- category — предмет;
- value — номер класса.
 
## Запуск
python main.py
 
## Выполненные операции
CREATE TABLE, INSERT, SELECT (все записи, категория
«Математика», value > 8, сортировка по value ASC),
UPDATE (id = 3: 8 → 9), DELETE (id = 6).
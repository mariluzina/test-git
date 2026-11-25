import shelve

# ---------- Програма 1: запис словника у файл ----------
# Хімічний елемент -> порядковий номер у таблиці Менделєєва
D = {
    'H': 1, 'He': 2, 'Li': 3, 'Be': 4, 'B': 5,
    'C': 6, 'N': 7, 'O': 8, 'F': 9, 'Ne': 10,
    'Na': 11, 'Mg': 12, 'Al': 13, 'Si': 14, 'P': 15, 'S': 16
}

with shelve.open('elements17.dat') as db:
    for key in D:
        db[key] = D[key]

# ---------- Програма 2: читання словника з файла ----------
with shelve.open('elements17.dat', "r") as db:
    print("Елементи з порядковими номерами від 1 до 10:")
    for key in db:
        if 1 <= db[key] <= 10:
            print(key, db[key])

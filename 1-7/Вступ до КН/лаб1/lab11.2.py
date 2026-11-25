import json

# Словник містить назви літер англійського алфавіту
# та частоту їх появи у тексті
data = {
    "a": 8, "b": 2, "c": 3, "d": 4, "e": 12,
    "f": 2, "g": 2, "h": 6, "i": 7, "j": 1,
    "k": 1, "l": 4, "m": 3, "n": 7, "o": 8,
    "p": 2, "q": 1, "r": 6, "s": 6, "t": 9,
    "u": 3, "v": 1, "w": 2, "x": 1, "y": 2,
    "z": 1
}

# Запис словника у JSON-файл
with open("letters17.json", "w", encoding="utf-8") as write_file:
    json.dump(data, write_file, indent=4)

print("Дані записано у файл letters17.json")

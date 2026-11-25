import json

# Читання даних із JSON-файла
with open("letters17.json", "r", encoding="utf-8") as read_file:
    data = json.load(read_file)

# Обчислення загальної кількості літер
total = 0

for key in data:
    total = total + data[key]

print("Загальна кількість літер:", total)

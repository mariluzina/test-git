import csv

# Читання даних із CSV-файла
csv_path = "books17.csv"

with open(csv_path, "r", encoding="utf-8") as f_obj:
    reader = csv.reader(f_obj)
    for row in reader:
        print(" ".join(row))

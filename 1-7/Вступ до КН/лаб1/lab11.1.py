import csv

# Словник містить дані про авторів книг
books = {
    "Тарас Шевченко": "Кобзар",
    "Леся Українка": "Лісова пісня",
    "Іван Франко": "Захар Беркут",
    "Михайло Коцюбинський": "Тіні забутих предків"
}

# Введення даних про 3-4 авторів
n = int(input("Введіть кількість авторів (3 або 4): "))

while n < 3 or n > 4:
    print("Потрібно ввести 3 або 4.")
    n = int(input("Введіть кількість авторів: "))

for i in range(n):
    author = input("Введіть автора: ")
    book = input("Введіть назву книги: ")
    books[author] = book

# Підготовка даних для запису у CSV-файл
fieldnames = ["author", "book"]
my_list = []

for author, book in books.items():
    inner_dict = {"author": author, "book": book}
    my_list.append(inner_dict)

# Запис словника у CSV-файл
path = "books17.csv"

with open(path, "w", newline="", encoding="utf-8") as out_file:
    writer = csv.DictWriter(out_file, delimiter=",", fieldnames=fieldnames)
    writer.writeheader()
    for row in my_list:
        writer.writerow(row)

print("Дані записано у файл", path)

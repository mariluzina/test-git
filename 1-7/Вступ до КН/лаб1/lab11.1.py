import csv

books = {
    "Тарас Шевченко": "Кобзар",
    "Леся Українка": "Лісова пісня",
    "Іван Франко": "Захар Беркут",
    "Михайло Коцюбинський": "Тіні забутих предків"
}

n = int(input("Введіть кількість авторів (3 або 4): "))
while n < 3 or n > 4:
    print("Потрібно ввести 3 або 4.")
    n = int(input("Введіть кількість авторів: "))

for i in range(n):
    author = input("Введіть автора: ")
    book = input("Введіть назву книги: ")
    books[author] = book

fieldnames = ["author", "book"]
my_list = []

for author, book in books.items():
    inner_dict = {"author": author, "book": book}
    my_list.append(inner_dict)

path = "books17.csv"

with open(path, "w", newline="", encoding="utf-8") as out_file:
    writer = csv.DictWriter(out_file, delimiter=",", fieldnames=fieldnames)
    writer.writeheader()
    for row in my_list:
        writer.writerow(row)

print("Дані записано у файл", path)

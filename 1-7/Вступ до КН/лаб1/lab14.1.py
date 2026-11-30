from bs4 import BeautifulSoup
import requests

words = input("Введіть 5-6 ключових слів через пробіл: ").split()
count = {}
for w in words:
    count[w] = 0

f = open('urls.txt', 'r')
urls = f.read().split()
f.close()

for url in urls:
    page = requests.get(url)
    if page.status_code == 200:
        print("OK", url)
        text = BeautifulSoup(page.text, 'html.parser').get_text().lower()
        for w in words:
            count[w] = count[w] + text.count(w.lower())
    else:
        print("Access denied", url)

print("Загальна кількість ключових слів на веб-сторінках:")
for w in count:
    print(w, "-", count[w])
from bs4 import BeautifulSoup
import requests

f = open('extensions.txt', 'r')
extensions = f.read().split()
f.close()

url = input("Введіть адресу веб-сторінки: ").strip()
page = requests.get(url, headers={'User-Agent': 'Mozilla/5.0'})
print("Код відповіді:", page.status_code)

if page.status_code == 200:
    print("OK")

    soup = BeautifulSoup(page.text, 'html.parser')
    links = []

    for tag in soup.find_all("a"):
        if tag.get('href'):
            links.append(tag.get('href'))

    for tag in soup.find_all("img"):
        if tag.get('src'):
            links.append(tag.get('src'))

    for ext in extensions:
        k = 0

        for link in links:
            if link.lower().split('?')[0].endswith("." + ext.lower()):
                k = k + 1

        print("Кількість посилань на файли ." + ext, "-", k)

else:
    print("Access denied")
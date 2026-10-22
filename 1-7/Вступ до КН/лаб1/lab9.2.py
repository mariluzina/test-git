D = {"AA1234BB": "Петренко",
     "KA5678CC": "Іваненко",
     "BC4321AX": "Шевченко",
     "AX1111KK": "Коваль"}

# перше завдання
L = sorted(D.items(), key=lambda item: item[1], reverse=True)
D = dict(L)
print(D)

# друге завдання
f = open("cars.txt", "w")
for key in D:
    f.write(key + ":" + D[key] + "\n")
f.close()
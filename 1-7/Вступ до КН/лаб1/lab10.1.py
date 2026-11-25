import pickle
import random

fname = "result17.bin"

# ---------- Програма 1: запис у бінарний файл ----------
N = int(input("Введіть N (N >= 6): "))

# Множина A: 7 випадкових цілих чисел у діапазоні [0; N]
A = set(random.sample(range(0, N + 1), 7))

# Множина B: 8 цілих чисел, кратних 17
B = set()
for i in range(1, 9):
    B.add(17 * i)

print("A =", A)
print("B =", B)

# Об'єднання множин
C = A | B
print("C =", C)

f = open(fname, 'wb')
pickle.dump(C, f)
f.close()

# ---------- Програма 2: читання з бінарного файла ----------
f = open(fname, 'rb')
C = pickle.load(f)
f.close()

# Множина не впорядкована, тому впорядковуємо числа
L = sorted(C)
half = len(L) // 2

print("Множина C =", C)
print("Перша половина чисел множини C:", L[:half])

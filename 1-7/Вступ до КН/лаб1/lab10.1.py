import pickle
import random

fname = "result17.bin"
N = int(input("Введіть N (N >= 6): "))
A = set(random.sample(range(0, N + 1), 7))
B = set()
for i in range(1, 9):
    B.add(17 * i)

print("A =", A)
print("B =", B)
C = A | B
print("C =", C)

f = open(fname, 'wb')
pickle.dump(C, f)
f.close()


a = int(input("Введіть a: "))
b = int(input("Введіть b: "))

A = set()
for i in range(1, a + 1):
    if a % i == 0:
        A.add(i)

B = set()
for i in range(1, b + 1):
    if b % i == 0:
        B.add(i)

print("Дільники a:", A)
print("Дільники b:", B)
print("Дільники a, на які не ділиться b:", A.difference(B))

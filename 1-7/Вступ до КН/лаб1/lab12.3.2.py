
import arifm

a = int(input("Введіть число: "))
b = int(input("Введіть число: "))
c = int(input("Введіть число: "))
d = int(input("Введіть число: "))

print("Добуток парних (a,b):", arifm.dobutok_parnyh(a, b))
print("Добуток парних (a,b,c,d):", arifm.dobutok_parnyh(a, b, c, d))

print("Сума непарних (a,b):", arifm.suma_neparnyh(a, b))
print("Сума непарних (a,b,c,d):", arifm.suma_neparnyh(a, b, c, d))

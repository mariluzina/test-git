from math import pi, tan, sin

r = lambda a: a / (2 * tan(pi / 5))  # радіус вписаного кола
R = lambda a: a / (2 * sin(pi / 5))  # радіус описаного кола

a = float(input("Введіть довжину сторони п'ятикутника: "))

print("Радіус вписаного кола r =", r(a))
print("Радіус описаного кола R =", R(a))

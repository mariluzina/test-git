import octagon

a = float(input("Введіть довжину сторони восьмикутника: "))
A = octagon.Oct(a)

print("Довжина сторони a =", A.a)
print("Радіус описаного кола R =", round(A.circumradius(), 3))
print("Радіус вписаного кола r =", round(A.inradius(), 3))

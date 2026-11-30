import random

def sum_arr(list1, N):
    if N == 0:
        return list1[0]
    else:
        return (list1[N] + sum_arr(list1, N - 1))

N = int(input("Введіть кількість чисел N: "))
List = [random.randint(3, 30) for i in range(N)]

print("Випадкові числа:", List)

n = len(List)
rez = sum_arr(List, n - 1)

print("Сума =", rez)

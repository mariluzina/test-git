# коди операторів
codes = {"050": "Vodafone", "066": "Vodafone", "095": "Vodafone", "099": "Vodafone",
         "067": "Kyivstar", "068": "Kyivstar", "096": "Kyivstar", "097": "Kyivstar", "098": "Kyivstar",
         "063": "lifecell", "073": "lifecell", "093": "lifecell"}

import os

path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "phones.txt")

f = open(path, "r", encoding="utf-8")
lines = f.readlines()
f.close()

# перше завдання
D = dict()
for line in lines:
    number = line.strip()
    code = number[-10:-7]
    if code in codes:
        oper = codes[code]
        if oper in D:
            D[oper] += 1
        else:
            D[oper] = 1
print(D)

# друге завдання
best = ""
for oper in D:
    if best == "" or D[oper] > D[best]:
        best = oper
T = (best, D[best])
print(T)
import pickle
fname = "result17.bin"

f = open(fname, 'rb')
C = pickle.load(f)
f.close()

L = sorted(C)
half = len(L) // 2

print("Множина C =", C)
print("Перша половина чисел множини C:", L[:half])


def dobutok_parnyh(*args):
    s = 1
    for elem in args:
        if elem % 2 == 0:
            s *= elem
    return s


def suma_neparnyh(*args):
    s = 0
    for elem in args:
        if elem % 2 != 0:
            s += elem
    return s

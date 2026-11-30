import math

class Oct:
    # правильний восьмикутник
    def __init__(self, a1):
        print("Object created")
        self.a = float(a1)          # довжина сторони

    def circumradius(self):
        # радіус описаного кола: R = a / (2 * sin(pi / 8))
        R = self.a / (2 * math.sin(math.pi / 8))
        return R

    def inradius(self):
        # радіус вписаного кола: r = a / (2 * tan(pi / 8))
        r = self.a / (2 * math.tan(math.pi / 8))
        return r

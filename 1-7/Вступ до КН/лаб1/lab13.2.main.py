import phone

# об'єкт батьківського класу
A = phone.Phone("Panasonic", "KX-TS2350", 2015)
A.display()
A.call("0441234567")

print()

# об'єкт дочірнього класу
B = phone.Mobile("Samsung", "Galaxy A54", 2023, 5000, 60)
B.display()
B.call("0501234567")            # успадкований метод
B.send_sms("0671234567", "Привіт!")
B.charge(25)
B.charge(30)                    # заряд не перевищує 100 %
B.display()

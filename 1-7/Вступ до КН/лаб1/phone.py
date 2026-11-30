class Phone:
    # телефон
    def __init__(self, brand1, model1, year1):
        self.brand = str(brand1)
        self.model = str(model1)
        self.year = int(year1)

    def display(self):
        print("Brand =", self.brand, " Model =", self.model, " Year =", self.year)

    def call(self, number):
        print(self.brand, self.model, ": виклик на номер", number)


class Mobile(Phone):
    # мобільний телефон (дочірній клас)
    def __init__(self, brand1, model1, year1, battery1, level1):
        Phone.__init__(self, brand1, model1, year1)
        self.battery = int(battery1)     # ємність акумулятора, мА·год
        self.level = int(level1)         # рівень заряду, %

    # перевизначений метод
    def display(self):
        print("Brand =", self.brand, " Model =", self.model, " Year =", self.year,
              " Battery =", self.battery, "mAh", " Level =", self.level, "%")

    def send_sms(self, number, text):
        print(self.brand, self.model, ": SMS на номер", number, "-", text)

    def charge(self, percent):
        self.level = min(100, self.level + int(percent))
        print("Рівень заряду після зарядки:", self.level, "%")

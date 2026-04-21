class Money:
    def __init__(self, dollars, cents):
        self.total_cents = dollars * 100 + cents

    def __str__(self):
        return f"Ваше состояние составляет {self.dollars} долларов {self.cents} центов"

    @property
    def dollars(self):
        return self.total_cents // 100

    @dollars.setter
    def dollars(self, value: int):
        if not isinstance(value, int) or value < 0:
            print("Error dollars")
            return
        self.total_cents = value * 100 + self.cents

    @property
    def cents(self):
        return self.total_cents % 100

    @cents.setter
    def cents(self, value: int):
        if not isinstance(value, int) or value < 0 or value >= 100:
            print("Error cents")
            return
        self.total_cents = self.dollars * 100 + value

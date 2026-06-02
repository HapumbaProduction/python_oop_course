class Counter:
    def start_from(self, a=0):
        self.a = a

    def increment(self):
        self.a += 1

    def display(self):
        print(f"Текущее значение счетчика = {self.a}")

    def reset(self):
        self.a = 0

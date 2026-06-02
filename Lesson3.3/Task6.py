class Numbers:
    def __init__(self, *args):
        self.numbers = list(args)

    def add_number(self, number):
        self.numbers.append(number)

    def get_positive(self):
        return [i for i in self.numbers if i > 0]

    def get_negative(self):
        return [i for i in self.numbers if i < 0]

    def get_zeroes(self):
        return [i for i in self.numbers if i == 0]
class Zebra:
    def __init__(self, counter=0):
        self.counter = counter

    def which_stripe(self):
        self.counter += 1
        print("Полоска белая") if self.counter % 2 != 0 else print("Полоска черная")

    def run_away(self):
        print("Oh, Sugar Honey Ice Tea")
class Laptop:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price
        self.laptop_name = self.brand + ' ' + self.model

laptop1 = Laptop('test-1', 'laptop-1', '10')
laptop2 = Laptop('test-2', 'laptop-2', '10')


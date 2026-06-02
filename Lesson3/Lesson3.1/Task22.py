class Point:

    def set_coordinates(self, x, y):
        self.x = x
        self.y = y

    def get_distance_to_origin(self):
        if hasattr(self, 'x') and hasattr(self, 'y'):
            return (self.x ** 2 + self.y ** 2) ** 0.5
        return None

    def display(self):
        if hasattr(self, 'x') and hasattr(self, 'y'):
            print(f"Point({self.x}, {self.y})")
        else:
            print('Координаты не заданы')

    def get_distance(self, other):
        if isinstance(other, Point):
            if hasattr(other, 'x') and hasattr(other, 'y'):
                return ((self.x - other.x) ** 2 + (self.y - other.y) ** 2) ** 0.5
            print("Координаты не заданы")
            return None
        print("Передана не точка")
        return None

class Point:

    def set_coordinates(self, x, y):
        self.x = x
        self.y = y

    def get_distance_to_origin(self):
        if not hasattr(self, 'x') or not hasattr(self, 'y'):
            return None
        else:
            return (self.x ** 2 + self.y ** 2) ** 0.5

    def display(self):
        if not hasattr(self, 'x') or not hasattr(self, 'y'):
            print("Координаты не заданы")
        else:
            print(f"Point({self.x}, {self.y})")

class Triangle:
    def __init__(self, a, b, c):
        self.a = a
        self.b = b
        self.c = c

    def is_exists(self):
        if self.a + self.b > self.c and self.a + self.c > self.b and self.b + self.c > self.a:
            return True
        return False

    def is_equilateral(self):
        if self.a == self.b and self.a == self.c and self.b == self.c:
            return True
        return False

    def is_isosceles(self):
        if self.is_exists():
            if (self.a == self.b) or (self.a == self.c) or (self.b == self.c):
                return True
        return False

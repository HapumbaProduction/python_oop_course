class Celsius:
    def __init__(self, temperature):
        self.temperature = temperature

    @property
    def temperature(self):
        return self._temperature

    @temperature.setter
    def temperature(self, value):
        if value < -273.15:
            raise ValueError("Температура ниже абсолютного нуля!")
        self._temperature = value

    def to_fahrenheit(self):
        return (self._temperature * 1.8) + 32

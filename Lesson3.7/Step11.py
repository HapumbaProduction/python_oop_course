class File:
    units = {
        'KB': 1024,
        'MB': 1024 ** 2,
        'GB': 1024 ** 3,
    }

    def __init__(self, size_in_bytes):
        self._size_in_bytes = size_in_bytes

    @property
    def size(self):
        val = self._size_in_bytes

        if val < self.units['KB']:
            return f"{val} B"

        elif val < self.units['MB']:
            return f"{val / self.units['KB']:.2f} KB"

        elif val < self.units['GB']:
            return f"{val / self.units['MB']:.2f} MB"

        else:
            return f"{val / self.units['GB']:.2f} GB"

    @size.setter
    def size(self, value):
        if not isinstance(value, (int, float)) or value < 0:
            raise ValueError("Размер должен быть неотрицательным числом")
        self._size_in_bytes = value


file = File(5)
assert file.size == "5 B"
file.size = 1023
assert file.size == "1023 B"
file.size = 1024
assert file.size == "1.00 KB"

file_1 = File(1500000)
assert file_1._size_in_bytes == 1500000
assert file_1.size == "1.43 MB", f"{file.size}"

file_2 = File(1500)
assert file_2.size == "1.46 KB"

file_3 = File(2789326322)
assert file_3.size == "2.60 GB"
file_3.size = 1073741824
assert file_3.size == "1.00 GB"

print('Good')

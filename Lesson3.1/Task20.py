class Constructor:

    def add_atribute(self, atribute_name: str, atribute_value: str):
        setattr(self, atribute_name, atribute_value)

    def display(self):
        print(self.__dict__)

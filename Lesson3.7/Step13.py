class Notebook:
    def __init__(self, notes: list) -> None:
        self.notes_list = notes

    @property
    def notes_list(self):
        counter = 1
        for notes in self._notes_list:
            print(f'{counter}. {notes}')
            counter += 1

    @notes_list.setter
    def notes_list(self, value):
        self._notes_list = value

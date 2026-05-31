from models.PhoneBookModel import PhoneBookModel
from PhoneBookView import PhoneBookView

class PhoneBookController:
    """Класс для управления бизнес-логикой программы."""
    def __init__(self, model: PhoneBookModel, view: PhoneBookView):
        self.model = model
        self.view = view
    def run(self):
        command: str = ''
        i: int = 0
        while command != 'exit':
            if i == 0:
                command = self.view.show_menu()
            else:
                command = self.view.get_input()
            i += 1
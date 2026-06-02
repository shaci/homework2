from models.FileReader import FileReader
from models.FileWriter import FileWriter
from models.Contact import Contact

class PhoneBookModel:
    """Бизнес-логика справочника. Управляет моделью данных."""
    def __init__(self, filename: str) -> None:
        self.reader: FileReader = FileReader(filename)
        self.writer: FileWriter = FileWriter(filename)
        # Ленивая или немедленная загрузка данных при старте
        self.contacts: list[Contact] = self.reader.load_contacts()    

    def get_all(self) -> list[Contact]:
        """Вернуть список всех контактов"""
        return self.contacts
    
    def add(self, contact: Contact) -> None:
        """Добавить контакт в список и сразу синхронизировать с файлом."""
        self.contacts.append(contact)
        self.writer.save_contacts(self.contacts)
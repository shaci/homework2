from models.FileReader import FileReader, Contacts
from models.FileWriter import FileWriter
from models.Contact import Contact

class PhoneBookModel:
    """Бизнес-логика справочника. Управляет моделью данных."""
    def __init__(self, filename: str) -> None:
        self.reader: FileReader = FileReader(filename)
        self.writer: FileWriter = FileWriter(filename)
        # Ленивая или немедленная загрузка данных при старте
        contacts: Contacts = self.reader.load_contacts()
        self.contacts: list[Contact] = contacts["contacts"]
        self.header: list[str] = contacts["header"]

    # получилось, что не используем этот метод
    def get_all(self) -> list[Contact]:
        """Вернуть список всех контактов"""
        return self.contacts
    
    def get_header(self) -> str:
        """Вернуть заголовок"""
        return self.header
    
    def get_all_csv(self) -> str:
        """Вернуть список всех контактов в формате csv"""
        result: list[str] = []
        for contact in self.contacts:
            result.append(contact.to_csv_row())
        return "\n".join(result)
    
    def add(self, contact: Contact) -> None:
        """Добавить контакт в список и сразу синхронизировать с файлом."""
        self.contacts.append(contact)
        self.writer.save_contacts(self.contacts, self.header)

    def get_id(self) -> int:         
        max_id = self.reader.get_max_id()
        new_id: int = max_id + 1
        return new_id


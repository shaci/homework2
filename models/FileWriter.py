import csv
from models.Contact import Contact
# from typing import Iterator
from collections.abc import Iterator
from models.Exceptions import FileAccessError

class FileWriter:
    """Класс, отвечающий за запись данных в файл."""
    def __init__(self, filename: str) -> None:
        self.filename: str = filename

    def save_contacts(self, contacts: list[Contact], header: list[str]) -> None:    
        """Сериализует список объектов Contact и сохраняет в CSV-файл."""
        try:
            with open(self.filename, 'w', newline='', encoding='utf-8') as file:
                writer = csv.writer(file)
                writer.writerow(header)
                for contact in contacts:
                    writer.writerow([contact.id, contact.name, contact.phone, contact.comment])
        except IOError as e:
            raise FileAccessError(f"Ошибка при записи в файл: {e}")
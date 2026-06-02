import csv
from models.Contact import Contact
# from typing import Iterator
from collections.abc import Iterator
from models.Exceptions import FileAccessError
from typing import TypedDict

class Contacts(TypedDict):
    header: str
    contacts: list[Contact]

class FileReader:
    """Класс, отвечающий за чтение данных из файла."""
    def __init__(self, filename: str) -> None:
        self.filename: str = filename
        self.try_create_file()

    def try_create_file(self) -> None:
        try:
            with open(self.filename, 'x') as f:
                f.write('id,name,phone,comment\n')
        except FileExistsError:
            pass # Игнорируем ошибку, ничего не делаем          

    def load_contacts(self) -> Contacts:
        """Читает CSV-файл и возвращает список объектов Contact."""
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                reader: Iterator[list[str]] = csv.reader(file)
                header = next(reader) # пропускаем первую строку
                data: list[list[str]] = list(reader)
                return {
                    "header": ', '.join(header),
                    "contacts": [Contact(int(item[0]), item[1], item[2], item[3]) for item in data]
                }
        except IOError as e:
            raise FileAccessError(f"Ошибка при чтении файла: {e}")
        
    def get_max_id(self) -> int:
        """Читает CSV-файл и возвращает максимальный id среди всех записей."""
        id: int = 1
        try:
            with open(self.filename, 'r', encoding='utf-8') as file:
                reader: Iterator[list[str]] = csv.reader(file)
                for row in reader:
                    if row[0].isdecimal():
                        if int(row[0]) > id:
                            id = int(row[0])
                return id
        except IOError as e:
            raise FileAccessError(f"Ошибка при чтении файла: {e}")                            
        
import csv
import io

class Contact:
    """Класс сущности контакта."""
    def __init__(self, id: int, name: str, phone: str, comment: str) -> None:
        self.id = id
        self.name = name
        self.phone = phone
        self.comment = comment

    #  в итоге не использую, но оставил
    def to_csv_row(self) -> str:
        """Возвращает одну CSV строку с данными объекта."""
        row_data: list[int | str] = [self.id, self.name, self.phone, self.comment]
        output: io.StringIO = io.StringIO() # работаем со строкой как с файлом
        writer = csv.writer(output, lineterminator="")
        writer.writerow(row_data)
        return output.getvalue()


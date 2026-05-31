class Contact:
    """Класс сущности контакта"""
    def __init__(self, id: int, name: str, phone: str, comment: str):
        self.id = id
        self.name = name
        self.phone = phone
        self.comment = comment

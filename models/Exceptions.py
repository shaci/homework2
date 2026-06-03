class PhoneBookError(Exception):
    """Базовое исключение для справочника"""
    pass

class UnknownCommandError(PhoneBookError):
    """Исключение для неизвестной команды"""
    pass

class InvalidParamError(PhoneBookError):
    """Исключение для неверных или отсутствующих параметров"""
    pass

class FileAccessError(PhoneBookError):
    """Исключение при ошибках работы с файлом."""
    pass

class UnknownIdError(PhoneBookError):
    """Исключение при не найденном id"""
    pass
from models.Exceptions import InvalidParamError
from typing import Callable, TypedDict, Union, NotRequired, Literal, TypeAlias

class BaseRule(TypedDict):
    message: str

class RuleRequired(BaseRule):
    type: Literal["required"]
    required: bool

class RuleNumber(BaseRule):
    type: Literal["number"]
    number: bool

class RulePattern(BaseRule):
    type: Literal["pattern"]
    pattern: str

Rule = Union[RuleRequired, RuleNumber, RulePattern]

class Field(TypedDict):
    rules: NotRequired[tuple[Rule, ...]]

FieldName: TypeAlias = Literal['name', 'phone', 'id', 'comment', 'search']

Fields = dict[FieldName, Field]

class Command(TypedDict):
    validate: NotRequired[Callable[[dict[str, str]], None]]
    fields: NotRequired[Fields]

CommandName: TypeAlias = Literal['show', 'add', 'remove', 'update', 'find', 'exit']

Commands = dict[CommandName, Command]

def validate_add(params: dict[str, str]) -> None:
    """Проверяет наличие параметров.

    Иногда выбрасывает InvalidParamError
    """
    if ('name' not in params):
        raise InvalidParamError("Отсутствует параметр name")
    if ('phone' not in params):
        raise InvalidParamError("Отсутствует параметр phone")

def validate_update(params: dict[str, str]) -> None:
    if ('id' not in params):
        raise InvalidParamError("Отсутствует параметр id")
    if ('name' not in params and 'phone' not in params and 'comment' not in params):
        raise InvalidParamError("Необходимо, чтобы был хотя бы один параметр из списка: name, phone, comment")

def validate_remove(params: dict[str, str]) -> None:
    if ('id' not in params):
        raise InvalidParamError("Отсутствует параметр id")    

allowed_commands: Commands = {
    "show": {},
    # "next": {}, 
    # "prev": {}, 
    "add": {
        "validate": validate_add,
        "fields": {
            "name": {
                "rules": (
                    {"type": "required", "required": True, "message": "Поле name не должно быть пустым"},
                )
            },
            "phone": {
                "rules": (
                    {"type": "required", "required": True, "message": "Поле phone не должно быть пустым"},
                    {
                        "type": "pattern",
                        "pattern": r'^(\+7|8)\s?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$', 
                        "message": "Поле phone должно совпадать с форматом российского номера (11 цифр, +7 или 8)"
                    },
                ),
            },
            "comment": {}
        }
    },
    "remove": {
        "validate": validate_remove,
        "fields": {
            "id": {
                "rules": (
                    {"type": "number", "number": True, "message": "Поле id должно быть числовым"},
                )
            }
        }
    },
    "update": {
        "validate": validate_update,
        "fields": {
            "id": {
                "rules": (
                    {"type": "number", "number": True, "message": "Поле id должно быть числовым"},
                )
            },
            "name": {
                "rules": (
                    {"type": "required", "required": True, "message": "Поле name не должно быть пустым"},
                )
            },
            "phone": {
                "rules": (
                    {"type": "required", "required": True, "message": "Поле phone не должно быть пустым"},
                    {
                        "type": "pattern",
                        "pattern": r'^(\+7|8)\s?\(?\d{3}\)?[\s\-]?\d{3}[\s\-]?\d{2}[\s\-]?\d{2}$', 
                        "message": "Поле phone должно совпадать с форматом российского номера (11 цифр, +7 или 8)"
                    },
                ),
            },
            "comment": {}
        }
    }, 
    "find": {
        "fields": {
            "search": {},
            "id": {},
            "name": {},
            "phone": {},
            "comment": {}
        }
    },
    "exit": {}, 
    # "help": {}
}

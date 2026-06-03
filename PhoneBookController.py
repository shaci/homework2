import re
from models.PhoneBookModel import PhoneBookModel
from PhoneBookView import PhoneBookView
from config import allowed_commands, CommandName
from models.Exceptions import UnknownCommandError, InvalidParamError, PhoneBookError
from typing import TypedDict, Literal
from models.Contact import Contact

class ParsedCommand(TypedDict):
    command_name: CommandName
    params: dict[str, str]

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
            try:
                parsed_command: ParsedCommand = self.parse_command_and_params(command)
                # print(parsed_command)
                self.execute_command(parsed_command)
            except PhoneBookError as e:
                self.view.show_error(str(e))

    def execute_command(self, parsed_command: ParsedCommand):
        command_name: str = parsed_command["command_name"]
        params: dict[str, str] = parsed_command["params"]
        match command_name:
            case "show":
                header: str = ",".join(self.model.get_header())
                contacts: str = self.model.get_all_csv()
                self.view.show_message(f"{header}\n{contacts}", True)
            case "add":
                id: int = self.model.get_id()
                contact = Contact(id, params["name"], params["phone"], params["comment"] if "comment" in params else "")
                self.model.add(contact)
                self.view.show_message("запись добавлена, id записи: " + str(id))
            case "remove":
                self.model.remove(int(params["id"]))
                # сюда пройдем, если не будет выброшено исключение в вызове
                self.view.show_message("запись удалена, id записи: " + str(params["id"]))
            case "update":
                self.model.update(params)
                # сюда пройдем, если не будет выброшено исключение в вызове
                self.view.show_message("запись обновлена, id записи: " + str(params["id"]))
            case "find":
                search_result: list[Contact] = self.model.find(params)
                result: str = ""
                if search_result:
                    result += ",".join(self.model.get_header()) + "\n"
                    for contact in search_result:
                        result += contact.to_csv_row() + "\n"
                else:
                    result = "Совпадения не найдены" 
                self.view.show_message(result, True)
            case "exit":
                pass
            case _:
                self.view.show_error("Неизвестная команда")

    def parse_command_and_params(self, command: str) -> ParsedCommand:
        command_name: str | None = None
        params: dict[str, str] | None = None

        # Если в команде есть комментарий в кавычках, удалим кавычки
        command = re.sub(r'(comment=)"([^"]*)"', r'\1\2', command)
        parts: list[str] = command.split()
        if (parts):
            command_name = parts.pop(0)
        if command_name not in allowed_commands:
            raise UnknownCommandError("Неизвестная команда")
        params = self.parse_params(parts)
        self.validate_params(command_name, params)
        return {"command_name": command_name, "params": params}

    def parse_params(self, parts: list[str]) -> dict[str, str]:
        params: dict[str, str] = {}
        for param in parts:
            split_res: list[str] = param.split("=")
            if (split_res):
                params[split_res[0]] = split_res[1]
        return params
    
    def validate_params(self, command_name: CommandName, params: dict[str, str]) -> None:
        command = allowed_commands[command_name]
        if "validate" in command:
            command["validate"](params)
        for key_field in params.keys():
            if key_field in command["fields"] and "rules" in command["fields"][key_field]:
                for rule in command["fields"][key_field]["rules"]:
                    if "number" in rule:
                        if not params[key_field].isdecimal():
                            raise InvalidParamError(rule["message"])
                    if "required" in rule:
                        if not params[key_field]:
                            raise InvalidParamError(rule["message"])
                    if "pattern" in rule and rule["type"] == "pattern":
                        if not re.match(rule["pattern"], params[key_field]):
                            raise InvalidParamError(rule["message"])         
        
        
    
    

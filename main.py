from models.PhoneBookModel import PhoneBookModel
from PhoneBookView import PhoneBookView
from PhoneBookController import PhoneBookController

filename: str = "users.csv"

model = PhoneBookModel(filename)
view = PhoneBookView()

controller = PhoneBookController(model, view)
controller.run()

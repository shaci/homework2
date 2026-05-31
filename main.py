from models.PhoneBookModel import PhoneBookModel
from PhoneBookView import PhoneBookView
from PhoneBookController import PhoneBookController

model = PhoneBookModel()
view = PhoneBookView()

controller = PhoneBookController(model, view)
controller.run()

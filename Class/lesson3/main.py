from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi("./Lesson3/Lesson3.ui", self)
        self.stackedWidget.width = self.width
        self.stackedWidget.height = self.height

        self.buttonPage1.clicked.connect(self.change_page1)
        self.buttonPage2.clicked.connect(self.change_page2)


    def change_page2(self):
        print("Đã nhấn")
        self.stackedWidget.setCurrentWidget(self.page_2)

    def change_page1(self):
        print("Đã nhấn")
        self.stackedWidget.setCurrentWidget(self.page_1)

app = QApplication([])
window = MainWindow()
window.show()

app.exec()
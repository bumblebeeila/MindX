from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        uic.loadUi("widget_lab.ui", self)

app = QApplication([])

window = MainWindow()
window.show()

app.exec()
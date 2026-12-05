from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi("./BaiTap/lesson3/BTlesson3.ui", self)

        self.stackedWidget.resize(self.width(), self.height())
        self.stackedWidget.setStyleSheet(
            "QStackedWidget { background-color: lightblue; }"
        )

        self.lblResultShowing = True

        self.btnLblChange.clicked.connect(self.lbl_change)
        self.btnLblGet.clicked.connect()
        self.btnLblDelete.clicked.connect()
        self.btnLblToggle.clicked.connect()

    def lbl_set(self, text="Hello"):
        self.lblResult.setText(text)

    def lbl_clear(self):
        self.lblResult.clear()

    def lbl_toggle(self):
        if self.lblResultShowing: 
            self.lblResult.hide()
        else:
            self.lblResult.show()

        self.lblResultShowing ^= 1

app = QApplication([])

window = MainWindow()
window.show()

app.exec()
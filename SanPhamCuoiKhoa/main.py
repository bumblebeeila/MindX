from PyQt6.uic import loadUi  # pyright: ignore[reportPrivateImportUsage]
from PyQt6.QtWidgets import QApplication, QMainWindow, QLabel
from PyQt6.QtCore import Qt
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent

class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()
        loadUi(str(BASE_DIR / "SPCK.ui"), self)

        # self.setWindowFlag(Qt.WindowType.FramelessWindowHint)

        for label in self.findChildren(QLabel):
            if not label.text().strip(): # empty (include spaces)
                continue

            label.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
            label.setCursor(Qt.CursorShape.IBeamCursor)

            

app = QApplication([])

window = MainWindow()
window.show()

app.exec()
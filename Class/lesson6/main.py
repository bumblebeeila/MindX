from PyQt6 import uic
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox


class MainWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        uic.loadUi("./lesson6/lesson6.ui", self)

        self.addButton.clicked.connect(self.add_task)

        with open("./lesson6/tasks.txt", "a", encoding="utf-8") as file:
            pass

        self.load_tasks()

    def add_task(self):
        task = self.taskInput.text().strip()

        # Kiểm tra task rỗng
        if task == "":
            QMessageBox.warning(
                self,
                "Thông báo",
                "Vui lòng nhập Task!"
            )
            return

        # Kiểm tra task trùng
        with open("tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()

        for i in range(len(tasks)):
            tasks[i] = tasks[i].strip()

        if task in tasks:
            QMessageBox.warning(
                self,
                "Cảnh báo",
                "Task đã tồn tại!"
            )
            return

        # Khi qua kiểm tra thì mới được thêm task
        with open("./lesson6/tasks.txt", "a", encoding="utf-8") as file:
            file.write(task + "\n")

        # clear lineEdit và update litWidget
        self.taskInput.clear()
        self.load_tasks()

    def load_tasks(self):
        self.taskList.clear()

        with open("./lesson6/tasks.txt", "r", encoding="utf-8") as file:
            tasks = file.readlines()
            print(tasks)

        for task in tasks:
            task = task.strip()
            self.taskList.addItem(task)


app = QApplication([])
window = MainWindow()

window.show()
app.exec()
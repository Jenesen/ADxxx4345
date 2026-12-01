import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from form import Ui_MainWindow

class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

app = QApplication(sys.argv)
w = Window()
w.show()
sys.exit(app.exec())
import sys
from PySide6.QtWidgets import QApplication, QMainWindow
from form import Ui_MainWindow
import db

class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)

        db.init_db()
        db.fill_random(50)
        self.show_last()

    def show_last(self):
        time, temp, heater, cooler = db.get_measurements(1)[0]
        self.lcd_temp.display(round(temp))
        self.label_heater.setText("Нагреватель: " + ("вкл" if heater else "выкл"))
        self.label_cooler.setText("Охлаждение: " + ("вкл" if cooler else "выкл"))
        self.statusbar.showMessage(f"{time}  |  событий в базе: {len(db.get_events(1000))}")

app = QApplication(sys.argv)
w = Window()
w.show()
sys.exit(app.exec())
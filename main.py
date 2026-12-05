import sys
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow
from form import Ui_MainWindow
import db

class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        db.init_db()

        self.temp = db.random_temperature()
        self.heater = False
        self.cooler = False
        self.auto = db.get_setting("mode") == "auto"

        for s in (self.slider_min, self.slider_max):
            s.setRange(10, 40)
        self.slider_min.setValue(int(float(db.get_setting("min_temp"))))
        self.slider_max.setValue(int(float(db.get_setting("max_temp"))))
        self.on_sliders()

        self.btn_auto.setCheckable(True)
        self.btn_auto.setChecked(self.auto)

        self.btn_on.clicked.connect(lambda: self.manual(heater=True))
        self.btn_off.clicked.connect(lambda: self.manual(heater=False))
        self.btn_on1.clicked.connect(lambda: self.manual(cooler=True))
        self.btn_off1.clicked.connect(lambda: self.manual(cooler=False))
        self.btn_auto.toggled.connect(self.set_auto)
        self.slider_min.valueChanged.connect(self.on_sliders)
        self.slider_max.valueChanged.connect(self.on_sliders)

        self.timer = QTimer(self)
        self.timer.timeout.connect(self.tick)
        self.btn_connect.clicked.connect(self.toggle_connect)

        self.refresh()

    def toggle_connect(self):
        if self.timer.isActive():
            self.timer.stop()
            self.btn_connect.setText("Подключить")
        else:
            self.timer.start(1000)
            self.btn_connect.setText("Отключить")

    def tick(self):
        self.temp = db.random_temperature(self.temp, self.heater, self.cooler)
        if self.auto:
            self.auto_control()
        db.add_measurement(self.temp, self.heater, self.cooler)
        self.refresh()

    def auto_control(self):
        lo, hi = self.slider_min.value(), self.slider_max.value()
        old = (self.heater, self.cooler)
        self.heater = self.temp < lo
        self.cooler = self.temp > hi
        if (self.heater, self.cooler) != old:
            if self.heater:
                db.add_event(f"Температура {self.temp} ниже нормы: нагреватель включён")
            elif self.cooler:
                db.add_event(f"Температура {self.temp} выше нормы: охлаждение включено")
            else:
                db.add_event(f"Температура {self.temp} в норме: всё выключено")

    def manual(self, heater=None, cooler=None):
        if self.auto:
            self.btn_auto.setChecked(False)
        if heater is not None:
            self.heater = heater
            if heater:
                self.cooler = False
        if cooler is not None:
            self.cooler = cooler
            if cooler:
                self.heater = False
        db.add_event(f"Вручную: нагреватель {'вкл' if self.heater else 'выкл'}, "
                     f"охлаждение {'вкл' if self.cooler else 'выкл'}")
        self.refresh()

    def set_auto(self, checked):
        self.auto = checked
        db.set_setting("mode", "auto" if checked else "manual")
        db.add_event("Автоматический режим " + ("включён" if checked else "выключен"))

    def on_sliders(self):
        lo, hi = self.slider_min.value(), self.slider_max.value()
        if lo >= hi:
            self.slider_min.setValue(hi - 1)
            return
        self.label_min_val.setText(f"Нагрев ниже: {lo}")
        self.label_max_val.setText(f"Охлаждение выше: {hi}")
        db.set_setting("min_temp", lo)
        db.set_setting("max_temp", hi)

    def refresh(self):
        self.lcd_temp.display(round(self.temp))
        self.label_heater.setText("Нагреватель: " + ("вкл" if self.heater else "выкл"))
        self.label_cooler.setText("Охлаждение: " + ("вкл" if self.cooler else "выкл"))
        self.statusbar.showMessage(f"Температура: {self.temp} °C")

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    sys.exit(app.exec())
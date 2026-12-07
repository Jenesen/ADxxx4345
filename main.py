import sys
from PySide6.QtCore import QTimer
from PySide6.QtWidgets import QApplication, QMainWindow
from form import Ui_MainWindow
import db
import serial_port


class Window(QMainWindow, Ui_MainWindow):
    def __init__(self):
        super().__init__()
        self.setupUi(self)
        db.init_db()

        self.temp = None
        self.heater = False
        self.cooler = False
        self.auto = db.get_setting("mode") == "auto"

        self.comboBox_port.clear()
        self.comboBox_port.addItems(serial_port.list_ports())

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
        if serial_port.is_connected():
            self.timer.stop()
            serial_port.disconnect()
            self.btn_connect.setText("Подключить")
            self.statusbar.showMessage("Порт закрыт")
            return
        try:
            serial_port.connect(self.comboBox_port.currentText())
        except Exception as error:
            self.statusbar.showMessage(f"Не удалось открыть порт: {error}")
            return
        self.heater = False
        self.cooler = False
        self.timer.start(300)
        self.btn_connect.setText("Отключить")
        self.statusbar.showMessage("Порт открыт, ждём данные от Arduino")
        self.refresh()

    def tick(self):
        data = serial_port.read_data()
        if data is None:
            return
        if "error" in data:
            self.statusbar.showMessage("Ошибка датчика температуры")
            return
        self.temp = data["temperature"]
        if self.auto:
            self.auto_control()
        db.add_measurement(self.temp, self.heater, self.cooler)
        self.refresh()

    def apply_state(self, heater, cooler):
        self.heater = heater
        self.cooler = cooler
        serial_port.send_command("HEATER", heater)
        serial_port.send_command("COOLER", cooler)

    def auto_control(self):
        lo, hi = self.slider_min.value(), self.slider_max.value()
        heater = self.temp < lo
        cooler = self.temp > hi
        if (heater, cooler) != (self.heater, self.cooler):
            self.apply_state(heater, cooler)
            if heater:
                db.add_event(f"Температура {self.temp} ниже нормы: нагреватель включён")
            elif cooler:
                db.add_event(f"Температура {self.temp} выше нормы: охлаждение включено")
            else:
                db.add_event(f"Температура {self.temp} в норме: всё выключено")

    def manual(self, heater=None, cooler=None):
        if not serial_port.is_connected():
            self.statusbar.showMessage("Сначала нажмите «Подключить»")
            return
        if self.auto:
            self.btn_auto.setChecked(False)
        new_heater, new_cooler = self.heater, self.cooler
        if heater is not None:
            new_heater = heater
            if heater:
                new_cooler = False
        if cooler is not None:
            new_cooler = cooler
            if cooler:
                new_heater = False
        self.apply_state(new_heater, new_cooler)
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
        if self.temp is None:
            self.lcd_temp.display("--")
        else:
            self.lcd_temp.display(round(self.temp))
            self.statusbar.showMessage(f"Температура: {self.temp} °C")
        self.label_heater.setText("Нагреватель: " + ("вкл" if self.heater else "выкл"))
        self.label_cooler.setText("Охлаждение: " + ("вкл" if self.cooler else "выкл"))

    def closeEvent(self, event):
        serial_port.disconnect()
        super().closeEvent(event)


if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = Window()
    w.show()
    sys.exit(app.exec())

# -*- coding: utf-8 -*-

################################################################################
## Form generated from reading UI file 'form.ui'
##
## Created by: Qt User Interface Compiler version 6.12.1
##
## WARNING! All changes made in this file will be lost when recompiling UI file!
################################################################################

from PySide6.QtCore import (QCoreApplication, QDate, QDateTime, QLocale,
    QMetaObject, QObject, QPoint, QRect,
    QSize, QTime, QUrl, Qt)
from PySide6.QtGui import (QBrush, QColor, QConicalGradient, QCursor,
    QFont, QFontDatabase, QGradient, QIcon,
    QImage, QKeySequence, QLinearGradient, QPainter,
    QPalette, QPixmap, QRadialGradient, QTransform)
from PySide6.QtWidgets import (QApplication, QComboBox, QFrame, QGridLayout,
    QGroupBox, QHBoxLayout, QLCDNumber, QLabel,
    QMainWindow, QMenuBar, QPushButton, QSizePolicy,
    QSlider, QStatusBar, QVBoxLayout, QWidget)

class Ui_MainWindow(object):
    def setupUi(self, MainWindow):
        if not MainWindow.objectName():
            MainWindow.setObjectName(u"MainWindow")
        MainWindow.resize(800, 600)
        MainWindow.setStyleSheet(u"QWidget { background:#1e2430; color:white; font-size:14px; }\n"
"QGroupBox { border:1px solid #4fc3f7; border-radius:8px; margin-top:14px; }\n"
"QGroupBox::title { color:#4fc3f7; left:10px; subcontrol-origin:margin; }\n"
"QPushButton { background:#2d6cdf; border-radius:6px; padding:8px; }\n"
"QPushButton:hover { background:#4a86f0; }\n"
"QPushButton:checked { background:#e67e22; }\n"
"#btn_on { background:#c0392b; }\n"
"#btn_off { background:#c0392b; }\n"
"QLCDNumber { color:#4fc3f7; }\n"
"QSlider::groove:horizontal { height:6px; background:#3a4560; }\n"
"QSlider::handle:horizontal { background:#4fc3f7; width:16px; margin:-5px 0; border-radius:8px; }")
        self.centralwidget = QWidget(MainWindow)
        self.centralwidget.setObjectName(u"centralwidget")
        self.verticalLayout_4 = QVBoxLayout(self.centralwidget)
        self.verticalLayout_4.setObjectName(u"verticalLayout_4")
        self.horizontalLayout_2 = QHBoxLayout()
        self.horizontalLayout_2.setObjectName(u"horizontalLayout_2")
        self.comboBox_port = QComboBox(self.centralwidget)
        self.comboBox_port.addItem("")
        self.comboBox_port.setObjectName(u"comboBox_port")

        self.horizontalLayout_2.addWidget(self.comboBox_port)

        self.btn_connect = QPushButton(self.centralwidget)
        self.btn_connect.setObjectName(u"btn_connect")

        self.horizontalLayout_2.addWidget(self.btn_connect)


        self.verticalLayout_4.addLayout(self.horizontalLayout_2)

        self.groupBox = QGroupBox(self.centralwidget)
        self.groupBox.setObjectName(u"groupBox")
        self.verticalLayout_3 = QVBoxLayout(self.groupBox)
        self.verticalLayout_3.setObjectName(u"verticalLayout_3")
        self.lcd_temp = QLCDNumber(self.groupBox)
        self.lcd_temp.setObjectName(u"lcd_temp")
        self.lcd_temp.setFrameShape(QFrame.Shape.Box)
        self.lcd_temp.setDigitCount(2)
        self.lcd_temp.setSegmentStyle(QLCDNumber.SegmentStyle.Filled)

        self.verticalLayout_3.addWidget(self.lcd_temp)

        self.horizontalLayout = QHBoxLayout()
        self.horizontalLayout.setObjectName(u"horizontalLayout")
        self.label_heater = QLabel(self.groupBox)
        self.label_heater.setObjectName(u"label_heater")

        self.horizontalLayout.addWidget(self.label_heater)

        self.label_cooler = QLabel(self.groupBox)
        self.label_cooler.setObjectName(u"label_cooler")

        self.horizontalLayout.addWidget(self.label_cooler)


        self.verticalLayout_3.addLayout(self.horizontalLayout)


        self.verticalLayout_4.addWidget(self.groupBox)

        self.groupBox_2 = QGroupBox(self.centralwidget)
        self.groupBox_2.setObjectName(u"groupBox_2")
        self.verticalLayout_2 = QVBoxLayout(self.groupBox_2)
        self.verticalLayout_2.setObjectName(u"verticalLayout_2")
        self.gridLayout_2 = QGridLayout()
        self.gridLayout_2.setObjectName(u"gridLayout_2")
        self.btn_off = QPushButton(self.groupBox_2)
        self.btn_off.setObjectName(u"btn_off")

        self.gridLayout_2.addWidget(self.btn_off, 1, 0, 1, 1)

        self.btn_on = QPushButton(self.groupBox_2)
        self.btn_on.setObjectName(u"btn_on")

        self.gridLayout_2.addWidget(self.btn_on, 0, 0, 1, 1)

        self.btn_off1 = QPushButton(self.groupBox_2)
        self.btn_off1.setObjectName(u"btn_off1")

        self.gridLayout_2.addWidget(self.btn_off1, 3, 0, 1, 1)

        self.btn_on1 = QPushButton(self.groupBox_2)
        self.btn_on1.setObjectName(u"btn_on1")

        self.gridLayout_2.addWidget(self.btn_on1, 2, 0, 1, 1)


        self.verticalLayout_2.addLayout(self.gridLayout_2)


        self.verticalLayout_4.addWidget(self.groupBox_2)

        self.groupBox_3 = QGroupBox(self.centralwidget)
        self.groupBox_3.setObjectName(u"groupBox_3")
        self.verticalLayout = QVBoxLayout(self.groupBox_3)
        self.verticalLayout.setObjectName(u"verticalLayout")
        self.btn_auto = QPushButton(self.groupBox_3)
        self.btn_auto.setObjectName(u"btn_auto")

        self.verticalLayout.addWidget(self.btn_auto)

        self.gridLayout = QGridLayout()
        self.gridLayout.setObjectName(u"gridLayout")
        self.label_min_val = QLabel(self.groupBox_3)
        self.label_min_val.setObjectName(u"label_min_val")

        self.gridLayout.addWidget(self.label_min_val, 0, 0, 1, 1)

        self.slider_min = QSlider(self.groupBox_3)
        self.slider_min.setObjectName(u"slider_min")
        self.slider_min.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout.addWidget(self.slider_min, 1, 0, 1, 1)

        self.label_max_val = QLabel(self.groupBox_3)
        self.label_max_val.setObjectName(u"label_max_val")

        self.gridLayout.addWidget(self.label_max_val, 0, 1, 1, 1)

        self.slider_max = QSlider(self.groupBox_3)
        self.slider_max.setObjectName(u"slider_max")
        self.slider_max.setOrientation(Qt.Orientation.Horizontal)

        self.gridLayout.addWidget(self.slider_max, 1, 1, 1, 1)


        self.verticalLayout.addLayout(self.gridLayout)


        self.verticalLayout_4.addWidget(self.groupBox_3)

        MainWindow.setCentralWidget(self.centralwidget)
        self.menubar = QMenuBar(MainWindow)
        self.menubar.setObjectName(u"menubar")
        MainWindow.setMenuBar(self.menubar)
        self.statusbar = QStatusBar(MainWindow)
        self.statusbar.setObjectName(u"statusbar")
        MainWindow.setStatusBar(self.statusbar)

        self.retranslateUi(MainWindow)

        QMetaObject.connectSlotsByName(MainWindow)
    # setupUi

    def retranslateUi(self, MainWindow):
        MainWindow.setWindowTitle(QCoreApplication.translate("MainWindow", u"MainWindow", None))
        self.comboBox_port.setItemText(0, QCoreApplication.translate("MainWindow", u"com3", None))

        self.btn_connect.setText(QCoreApplication.translate("MainWindow", u"\u041f\u043e\u0434\u043a\u043b\u044e\u0447\u0438\u0442\u044c", None))
        self.groupBox.setTitle(QCoreApplication.translate("MainWindow", u"\u0421\u043e\u0441\u0442\u043e\u044f\u043d\u0438\u0435  ", None))
        self.label_heater.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0433\u0440\u0435\u0432\u0430\u0442\u0435\u043b\u044c: \u0432\u044b\u043a\u043b", None))
        self.label_cooler.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0445\u043b\u0430\u0436\u0434\u0435\u043d\u0438\u0435: \u0432\u044b\u043a\u043b", None))
        self.groupBox_2.setTitle(QCoreApplication.translate("MainWindow", u"\u0420\u0443\u0447\u043d\u043e\u0439 \u0440\u0435\u0436\u0438\u043c", None))
        self.btn_off.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c: \u043d\u0430\u0433\u0440\u0435\u0432 ", None))
        self.btn_on.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c: \u043d\u0430\u0433\u0440\u0435\u0432", None))
        self.btn_off1.setText(QCoreApplication.translate("MainWindow", u"\u0412\u044b\u043a\u043b\u044e\u0447\u0438\u0442\u044c: \u043e\u0445\u043b\u0430\u0436\u0434\u0435\u043d\u0438\u0435", None))
        self.btn_on1.setText(QCoreApplication.translate("MainWindow", u"\u0412\u043a\u043b\u044e\u0447\u0438\u0442\u044c: \u043e\u0445\u043b\u0430\u0436\u0434\u0435\u043d\u0438\u0435", None))
        self.groupBox_3.setTitle(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0440\u0435\u0436\u0438\u043c ", None))
        self.btn_auto.setText(QCoreApplication.translate("MainWindow", u"\u0410\u0432\u0442\u043e\u043c\u0430\u0442\u0438\u0447\u0435\u0441\u043a\u0438\u0439 \u0440\u0435\u0436\u0438\u043c ", None))
        self.label_min_val.setText(QCoreApplication.translate("MainWindow", u"\u041d\u0430\u0433\u0440\u0435\u0432 \u043d\u0438\u0436\u0435: 20", None))
        self.label_max_val.setText(QCoreApplication.translate("MainWindow", u"\u041e\u0445\u043b\u0430\u0436\u0434\u0435\u043d\u0438\u0435 \u0432\u044b\u0448\u0435: 28", None))
    # retranslateUi


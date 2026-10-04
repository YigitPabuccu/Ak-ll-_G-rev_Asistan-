import sys
from PyQt6.QtCore import Qt
from PyQt6.QtWidgets import (QApplication, QWidget, QHBoxLayout,
                             QVBoxLayout, QFrame, QLabel)
from ui_main_window import Ui_Form


class MainWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.ui = Ui_Form()
        self.ui.setupUi(self)

        # pageDashboard'ın dikey layout'u (Designer yerine kodda)
        page_lay = QVBoxLayout(self.ui.pageDashboard)
        page_lay.setContentsMargins(24, 20, 24, 20)
        page_lay.setSpacing(14)
        page_lay.addWidget(self.ui.topbar)
        page_lay.addWidget(self.ui.headerCard)
        page_lay.addWidget(self.ui.weatherCard)
        page_lay.addStretch()


        self.setWindowTitle("Uygulama İsmi")

        # Hava kartının layout'u (Designer'da vermediğimiz için kodda kuruyoruz)
        self.weather_layout = QHBoxLayout(self.ui.scrollAreaWidgetContents)
        self.weather_layout.setContentsMargins(0, 0, 0, 0)
        self.weather_layout.setSpacing(12)

        self.setup_navigation()
        self.set_weather([(f"{h:02d}:00", "☀️", f"{20 + h % 5}°C")
                          for h in range(8, 24)])
        self.setStyleSheet(QSS)

    def setup_navigation(self):
        u = self.ui
        u.btnDashBoard.clicked.connect(lambda: u.pages.setCurrentWidget(u.pageDashboard))
        u.btnTasks.clicked.connect(lambda: u.pages.setCurrentWidget(u.pageTasks))
        u.btnWeekly.clicked.connect(lambda: u.pages.setCurrentWidget(u.pageWeekly))
        u.btnStats.clicked.connect(lambda: u.pages.setCurrentWidget(u.pageStats))
        u.btnSettings.clicked.connect(lambda: u.pages.setCurrentWidget(u.pageSettings))

    def set_weather(self, items):
        """items = [("08:00", "☀️", "23°C"), ...] her uzunlukta olabilir"""
        lay = self.weather_layout
        while lay.count():
            w = lay.takeAt(0).widget()
            if w:
                w.deleteLater()

        for hour, icon, temp in items:
            slot = QFrame()
            slot.setObjectName("slot")
            slot.setFixedSize(90, 120)
            v = QVBoxLayout(slot)
            for text, name in ((icon, "icon"), (temp, "bold"), (hour, "small")):
                lb = QLabel(text)
                lb.setObjectName(name)
                lb.setAlignment(Qt.AlignmentFlag.AlignCenter)
                v.addWidget(lb)
            lay.addWidget(slot)
        lay.addStretch()


QSS = """
#slot { background: #eef1fb; border-radius: 12px; }
QLabel#icon { font-size: 26px; background: transparent; }
QLabel#bold { font-weight: bold; color: #222; background: transparent; }
QLabel#small { color: #667; background: transparent; }
"""

if __name__ == "__main__":
    app = QApplication(sys.argv)
    w = MainWindow()
    w.show()
    sys.exit(app.exec())
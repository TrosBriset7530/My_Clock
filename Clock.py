import sys
from PySide6.QtWidgets import QLabel, QWidget, QVBoxLayout, QApplication
from PySide6.QtCore import QTimer, QTime, Qt
from PySide6.QtGui import QFont, QFontDatabase
import psutil
# import time

def is_running_any(names):
    """Return True if any of the given process names are running."""
    running_processes = [p.info['name'] for p in psutil.process_iter(['name'])]
    return any(name in running_processes for name in names)

class Clock(QWidget):
    def __init__(self):
        super().__init__()
        self.setAttribute(Qt.WA_TranslucentBackground)
        self.setWindowFlags(Qt.FramelessWindowHint | Qt.WindowStaysOnTopHint)
        self.time_label = QLabel(self)
        self.timer = QTimer(self)
        self.initUI()

    def initUI(self):
        self.setWindowTitle("Clock")
        self.setGeometry(-25,-25, 150, 100)

        vbox = QVBoxLayout()
        vbox.addWidget(self.time_label)
        self.setLayout(vbox)

        self.time_label.setAlignment(Qt.AlignCenter)

        self.time_label.setStyleSheet(
            "font-size: 40px;" 
            #  "font-family : Poppins;"
            "color : white;"
            )

        font_id = QFontDatabase.addApplicationFont("DS-DIGII.TTF")
        font_family = QFontDatabase.applicationFontFamilies(font_id)[0]
        my_font = QFont(font_family, 150)
        self.time_label.setFont(my_font)

        self.timer.timeout.connect(self.showTime)
        self.timer.start(1000)
        self.showTime()
            
    def showTime(self):
        current_time = QTime.currentTime().toString("hh:mm")
        self.time_label.setText(current_time)

    def keyPressEvent(self, event):
        if event.key() == Qt.Key_F12:
            app.setQuitOnLastWindowClosed(True)

class Watcher:
    def __init__(self,target):
        self.Clock = None
        self.target = target
        self.check_timer = QTimer()
        self.check_timer.timeout.connect(self.check)
        self.check_timer.start(1000)

    def check(self):
        running = is_running_any(self.target)
        if running and not self.Clock:
            print("opened")
            self.Clock = Clock()
            self.Clock.show()
        elif not running and self.Clock:
            print("closed")
            self.Clock.close()
            self.Clock = None

if __name__ == "__main__":
    app = QApplication(sys.argv)
    targets = ["sublime_text.exe", "fdm.exe", "chrome.exe"]
    watcher = Watcher(targets)
    app.setQuitOnLastWindowClosed(False)
    sys.exit(app.exec())
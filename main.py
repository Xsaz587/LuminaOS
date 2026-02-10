import sys
import json
import os
from datetime import datetime
from PyQt5.QtWidgets import (QApplication, QMainWindow, QWidget, QVBoxLayout, 
                             QHBoxLayout, QLabel, QPushButton, QGridLayout, 
                             QFrame, QScrollArea, QMessageBox, QDesktopWidget)
from PyQt5.QtCore import Qt, QTimer, QSize, QPoint
from PyQt5.QtGui import QFont, QColor, QPixmap, QIcon, QLinearGradient, QPainter
from PyQt5.QtWidgets import QSystemTrayIcon, QMenu

from apps.calculator import CalculatorApp
from apps.text_editor import TextEditorApp
from apps.file_manager import FileManagerApp
from apps.settings import SettingsApp
from apps.terminal import TerminalApp
from apps.notes import NotesApp
from apps.browser import BrowserApp


class DesktopOS(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Beautiful OS")
        self.windows = {}
        self.theme = "dark"
        self.load_theme()
        self.init_ui()
        self.setup_taskbar()
        self.setup_system_tray()
        
    def load_theme(self):
        """Загрузить тему оформления"""
        with open('styles.css', 'r') as f:
            self.setStyleSheet(f.read())
    
    def init_ui(self):
        """Инициализировать главный интерфейс"""
        # Установить размер окна
        self.setGeometry(0, 0, 1920, 1080)
        
        # Главный виджет
        main_widget = QWidget()
        self.setCentralWidget(main_widget)
        main_layout = QVBoxLayout()
        main_layout.setContentsMargins(0, 0, 0, 0)
        
        # Рабочий стол
        desktop = QFrame()
        desktop.setObjectName("desktop")
        desktop_layout = QGridLayout()
        desktop_layout.setSpacing(30)
        desktop_layout.setContentsMargins(20, 20, 20, 100)
        
        # Создание иконок на рабочем столе
        apps_data = [
            ("💻 Файлы", "file_manager", FileManagerApp),
            ("📝 Блокнот", "text_editor", TextEditorApp),
            ("🧮 Калькулятор", "calculator", CalculatorApp),
            ("💾 Заметки", "notes", NotesApp),
            ("🌐 Браузер", "browser", BrowserApp),
            ("⚙️ Настройки", "settings", SettingsApp),
            ("🖥️ Терминал", "terminal", TerminalApp),
        ]
        
        row, col = 0, 0
        for label, app_id, app_class in apps_data:
            btn = self.create_desktop_icon(label, app_id, app_class)
            desktop_layout.addWidget(btn, row, col)
            col += 1
            if col >= 4:
                col = 0
                row += 1
        
        desktop.setLayout(desktop_layout)
        main_layout.addWidget(desktop, 1)
        
        main_widget.setLayout(main_layout)
        
        # Запустить обновление времени
        self.update_time()
        timer = QTimer()
        timer.timeout.connect(self.update_time)
        timer.start(1000)
    
    def create_desktop_icon(self, label, app_id, app_class):
        """Создать иконку приложения на рабочем столе"""
        btn = QPushButton(label)
        btn.setFixedSize(100, 100)
        btn.setObjectName("desktop_icon")
        btn.clicked.connect(lambda: self.open_app(app_id, app_class))
        return btn
    
    def setup_taskbar(self):
        """Создать панель задач"""
        # Создается как часть главного окна
        pass
    
    def setup_system_tray(self):
        """Установить систему трей"""
        tray = QSystemTrayIcon(self)
        menu = QMenu()
        menu.addAction("Открыть", self.showNormal)
        menu.addSeparator()
        menu.addAction("Выход", QApplication.quit)
        tray.setContextMenu(menu)
        tray.show()
    
    def open_app(self, app_id, app_class):
        """Открыть приложение"""
        if app_id not in self.windows or self.windows[app_id].isHidden():
            self.windows[app_id] = app_class()
            self.windows[app_id].show()
        else:
            self.windows[app_id].raise_()
            self.windows[app_id].activateWindow()
    
    def update_time(self):
        """Обновить время в статус-баре"""
        current_time = datetime.now().strftime("%H:%M:%S")
        self.statusBar().showMessage(f"   {current_time}   ")


def main():
    app = QApplication(sys.argv)
    
    # Установить шрифты приложения
    font = QFont("Segoe UI", 10)
    app.setFont(font)
    
    os_window = DesktopOS()
    os_window.show()
    
    sys.exit(app.exec_())


if __name__ == '__main__':
    main()

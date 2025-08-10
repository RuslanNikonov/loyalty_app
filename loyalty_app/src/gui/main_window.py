from PyQt5.QtWidgets import QMainWindow, QWidget, QVBoxLayout, QPushButton, QLabel, QSpacerItem
from PyQt5.QtCore import Qt
from .register_window import RegisterWindow
from .update_window import UpdateWindow
from .scan_window import ScanWindow


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Система лояльности")
        self.setGeometry(100, 100, 400, 500)
        self.setStyleSheet("background-color: black;")

        central_widget = QWidget()
        self.setCentralWidget(central_widget)
        layout = QVBoxLayout(central_widget)
        layout.setSpacing(15)

        title = QLabel("Система лояльности")
        title.setStyleSheet("font-size: 16px; font-weight: bold; color: white;")
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)

        layout.addSpacerItem(QSpacerItem(20, 20))

        btn_register = QPushButton("Зарегистрировать карту")
        btn_register.clicked.connect(self.open_register_window)
        btn_register.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_register)

        btn_update = QPushButton("Обновить скидку")
        btn_update.clicked.connect(self.open_update_window)
        btn_update.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_update)

        btn_scan = QPushButton("Сканировать QR")
        btn_scan.clicked.connect(self.open_scan_window)
        btn_scan.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_scan)

        btn_exit = QPushButton("Выход")
        btn_exit.clicked.connect(self.close)
        btn_exit.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_exit)

        layout.addStretch()
        print("DEBUG: Главное окно создано")

    def open_register_window(self):
        self.register_window = RegisterWindow()
        self.register_window.show()

    def open_update_window(self):
        self.update_window = UpdateWindow()
        self.update_window.show()

    def open_scan_window(self):
        self.scan_window = ScanWindow()
        self.scan_window.show()
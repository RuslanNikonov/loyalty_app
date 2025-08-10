from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QSpacerItem
from PyQt5.QtCore import Qt
from ..database import load_db
from ..qr_code import display_qr_code


class ScanWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Сканирование QR")
        self.setGeometry(100, 100, 400, 550)
        self.setStyleSheet("background-color: black;")

        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        lbl_card_id = QLabel("Введите ID карты:")
        lbl_card_id.setStyleSheet("font-size: 14px; color: white;")
        layout.addWidget(lbl_card_id)

        self.card_id_entry = QLineEdit()
        self.card_id_entry.setPlaceholderText("Введите ID карты")
        self.card_id_entry.setStyleSheet(
            "background-color: white; color: black; border: 2px solid black; padding: 5px; font-size: 14px;")
        layout.addWidget(self.card_id_entry)

        layout.addSpacerItem(QSpacerItem(20, 10))

        self.qr_label = QLabel()
        self.qr_label.setAlignment(Qt.AlignCenter)
        self.qr_label.setStyleSheet("border: 2px solid white; background-color: white;")
        self.qr_label.setFixedSize(220, 220)
        layout.addWidget(self.qr_label)

        btn_info = QPushButton("Получить информацию")
        btn_info.clicked.connect(self.show_info)
        btn_info.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_info)

        btn_close = QPushButton("Закрыть")
        btn_close.clicked.connect(self.close)
        btn_close.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_close)

        layout.addStretch()
        print("DEBUG: Окно сканирования создано, поля ввода настроены")

    def show_info(self):
        from PyQt5.QtWidgets import QMessageBox
        try:
            card_id = self.card_id_entry.text().strip()
            print(f"DEBUG: Введён ID карты: {card_id}")
            if not card_id or card_id == "Введите ID карты":
                QMessageBox.critical(None, "Ошибка", "Введите ID карты!")
                print("DEBUG: Пустой ID карты при сканировании")
                return
            if not card_id.isdigit():
                QMessageBox.critical(None, "Ошибка", "ID карты должен быть числом!")
                print("DEBUG: Ошибка - некорректный ID карты")
                return
            db = load_db()
            if card_id in db:
                display_qr_code(db[card_id]['qr_code'], self.qr_label)
                QMessageBox.information(None, "Информация",
                                        f"Клиент: {db[card_id]['name']}\nСкидка: {db[card_id]['discount']}%")
            else:
                QMessageBox.critical(None, "Ошибка", "Карта не найдена!")
                print(f"DEBUG: Карта ID {card_id} не найдена")
        except Exception as e:
            print(f"DEBUG: Ошибка в show_info: {e}")
            QMessageBox.critical(None, "Ошибка", f"Произошла ошибка при получении информации: {e}")
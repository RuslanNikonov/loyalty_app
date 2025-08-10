from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QSpacerItem
from PyQt5.QtCore import Qt
from ..database import load_db, save_db
from ..qr_code import generate_qr_code
from ..api import send_to_1c


class RegisterWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Регистрация карты")
        self.setGeometry(100, 100, 400, 550)
        self.setStyleSheet("background-color: black;")

        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        lbl_name = QLabel("Имя клиента:")
        lbl_name.setStyleSheet("font-size: 14px; color: white;")
        layout.addWidget(lbl_name)

        self.name_entry = QLineEdit()
        self.name_entry.setPlaceholderText("Введите имя")
        self.name_entry.setStyleSheet(
            "background-color: white; color: black; border: 2px solid black; padding: 5px; font-size: 14px;")
        layout.addWidget(self.name_entry)

        layout.addSpacerItem(QSpacerItem(20, 10))

        lbl_discount = QLabel("Процент скидки:")
        lbl_discount.setStyleSheet("font-size: 14px; color: white;")
        layout.addWidget(lbl_discount)

        self.discount_entry = QLineEdit()
        self.discount_entry.setPlaceholderText("Введите число (0-100)")
        self.discount_entry.setStyleSheet(
            "background-color: white; color: black; border: 2px solid black; padding: 5px; font-size: 14px;")
        layout.addWidget(self.discount_entry)

        layout.addSpacerItem(QSpacerItem(20, 10))

        self.qr_label = QLabel()
        self.qr_label.setAlignment(Qt.AlignCenter)
        self.qr_label.setStyleSheet("border: 2px solid white; background-color: white;")
        self.qr_label.setFixedSize(220, 220)
        layout.addWidget(self.qr_label)

        btn_register = QPushButton("Зарегистрировать")
        btn_register.clicked.connect(self.register)
        btn_register.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_register)

        btn_close = QPushButton("Закрыть")
        btn_close.clicked.connect(self.close)
        btn_close.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_close)

        layout.addStretch()
        print("DEBUG: Окно регистрации создано, поля ввода настроены")

    def register(self):
        from PyQt5.QtWidgets import QMessageBox
        client_name = self.name_entry.text().strip()
        discount_percent = self.discount_entry.text().strip()

        print(f"DEBUG: Попытка регистрации карты: имя={client_name}, скидка={discount_percent}")

        if not client_name or not discount_percent:
            QMessageBox.critical(None, "Ошибка", "Заполните все поля!")
            print("DEBUG: Ошибка - пустые поля")
            return

        try:
            discount_percent = float(discount_percent)
            if discount_percent < 0 or discount_percent > 100:
                raise ValueError("Скидка должна быть от 0 до 100%")
        except ValueError:
            QMessageBox.critical(None, "Ошибка", "Введите корректный процент скидки (число от 0 до 100)!")
            print("DEBUG: Ошибка - некорректная скидка")
            return

        db = load_db()
        card_id = str(len(db) + 1)
        qr_base64, img = generate_qr_code(card_id, self.qr_label)

        db[card_id] = {
            'name': client_name,
            'discount': discount_percent,
            'qr_code': qr_base64
        }
        save_db(db)

        qr_file = f"card_{card_id}.png"
        img.save(qr_file)

        send_to_1c(card_id, client_name, discount_percent)
        QMessageBox.information(None, "Успех",
                                f"Карта ID {card_id} зарегистрирована! QR сохранен в базе и в файле {qr_file}")
        print(f"DEBUG: Карта ID {card_id} успешно зарегистрирована")
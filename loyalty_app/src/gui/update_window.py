from PyQt5.QtWidgets import QWidget, QVBoxLayout, QPushButton, QLabel, QLineEdit, QSpacerItem
from ..database import load_db, save_db
from ..api import send_to_1c


class UpdateWindow(QWidget):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("Обновление скидки")
        self.setGeometry(100, 100, 400, 350)
        self.setStyleSheet("background-color: black;")

        layout = QVBoxLayout(self)
        layout.setSpacing(15)

        lbl_card_id = QLabel("ID карты:")
        lbl_card_id.setStyleSheet("font-size: 14px; color: white;")
        layout.addWidget(lbl_card_id)

        self.card_id_entry = QLineEdit()
        self.card_id_entry.setPlaceholderText("Введите ID")
        self.card_id_entry.setStyleSheet(
            "background-color: white; color: black; border: 2px solid black; padding: 5px; font-size: 14px;")
        layout.addWidget(self.card_id_entry)

        layout.addSpacerItem(QSpacerItem(20, 10))

        lbl_discount = QLabel("Новый процент скидки:")
        lbl_discount.setStyleSheet("font-size: 14px; color: white;")
        layout.addWidget(lbl_discount)

        self.discount_entry = QLineEdit()
        self.discount_entry.setPlaceholderText("Введите число (0-100)")
        self.discount_entry.setStyleSheet(
            "background-color: white; color: black; border: 2px solid black; padding: 5px; font-size: 14px;")
        layout.addWidget(self.discount_entry)

        layout.addSpacerItem(QSpacerItem(20, 10))

        btn_update = QPushButton("Обновить")
        btn_update.clicked.connect(self.update)
        btn_update.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_update)

        btn_close = QPushButton("Закрыть")
        btn_close.clicked.connect(self.close)
        btn_close.setStyleSheet(
            "font-size: 12px; padding: 10px; color: white; background-color: #333333; border-radius: 10px;")
        layout.addWidget(btn_close)

        layout.addStretch()
        print("DEBUG: Окно обновления скидки создано, поля ввода настроены")

    def update(self):
        from PyQt5.QtWidgets import QMessageBox
        card_id = self.card_id_entry.text().strip()
        new_discount = self.discount_entry.text().strip()

        print(f"DEBUG: Попытка обновления скидки: ID={card_id}, новая скидка={new_discount}")

        if not card_id or not new_discount:
            QMessageBox.critical(None, "Ошибка", "Заполните все поля!")
            print("DEBUG: Ошибка - пустые поля")
            return

        try:
            new_discount = float(new_discount)
            if new_discount < 0 or new_discount > 100:
                raise ValueError("Скидка должна быть от 0 до 100%")
        except ValueError:
            QMessageBox.critical(None, "Ошибка", "Введите корректный процент скидки (число от 0 до 100)!")
            print("DEBUG: Ошибка - некорректная скидка")
            return

        db = load_db()
        if card_id in db:
            db[card_id]['discount'] = new_discount
            save_db(db)
            send_to_1c(card_id, db[card_id]['name'], new_discount)
            QMessageBox.information(None, "Успех", f"Скидка для карты {card_id} обновлена!")
            print(f"DEBUG: Скидка для карты {card_id} обновлена")
        else:
            QMessageBox.critical(None, "Ошибка", "Карта не найдена!")
            print(f"DEBUG: Карта ID {card_id} не найдена")
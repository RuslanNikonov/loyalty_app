import json
import os
from PyQt5.QtWidgets import QMessageBox

DB_FILE = 'loyalty_cards.json'

def load_db():
    try:
        if os.path.exists(DB_FILE):
            with open(DB_FILE, 'r') as f:
                return json.load(f)
        return {}
    except Exception as e:
        print(f"DEBUG: Ошибка загрузки базы данных: {e}")
        return {}

def save_db(db):
    try:
        with open(DB_FILE, 'w') as f:
            json.dump(db, f, indent=4)
    except Exception as e:
        print(f"DEBUG: Ошибка сохранения базы данных: {e}")
        QMessageBox.critical(None, "Ошибка", f"Не удалось сохранить базу данных: {e}")
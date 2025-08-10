import requests
from PyQt5.QtWidgets import QMessageBox

ONE_C_API_URL = 'http://localhost:8080/api/loyalty'


def send_to_1c(card_id, client_name, discount_percent):
    print(f"DEBUG: Отправка в 1С: ID={card_id}, имя={client_name}, скидка={discount_percent}")

    data = {
        'card_id': card_id,
        'client_name': client_name,
        'discount': discount_percent
    }
    try:
        response = requests.post(ONE_C_API_URL, json=data)
        if response.status_code == 200:
            QMessageBox.information(None, "1С", "Данные успешно отправлены в 1С")
            print("DEBUG: Данные успешно отправлены в 1С")
        else:
            QMessageBox.critical(None, "Ошибка", f"Ошибка отправки в 1С: {response.status_code}")
            print(f"DEBUG: Ошибка отправки в 1С: {response.status_code}")
    except Exception as e:
        QMessageBox.critical(None, "Ошибка", f"Ошибка интеграции: {e}")
        print(f"DEBUG: Ошибка интеграции: {e}")
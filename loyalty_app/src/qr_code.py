import qrcode
import base64
from io import BytesIO
from PIL import Image
from PyQt5.QtGui import QPixmap, QImage
from PyQt5.QtCore import Qt


def generate_qr_code(card_id, qr_label=None):
    print(f"DEBUG: Генерация QR-кода для карты ID {card_id}")
    qr_data = f"card_id:{card_id}"
    qr = qrcode.QRCode(version=1, box_size=10, border=5)
    qr.add_data(qr_data)
    qr.make(fit=True)
    img = qr.make_image(fill='black', back_color='white')

    buffered = BytesIO()
    img.save(buffered, format="PNG")
    qr_base64 = base64.b64encode(buffered.getvalue()).decode('utf-8')

    if qr_label:
        try:
            base64.b64decode(qr_base64)
            qimage = QImage()
            qimage.loadFromData(BytesIO(base64.b64decode(qr_base64)).getvalue(), "PNG")
            qr_label.setPixmap(QPixmap.fromImage(qimage).scaled(200, 200, Qt.KeepAspectRatio))
            print(f"DEBUG: QR-код для карты ID {card_id} успешно отображён")
        except Exception as e:
            print(f"DEBUG: Ошибка отображения QR-кода: {e}")
            from PyQt5.QtWidgets import QMessageBox
            QMessageBox.critical(None, "Ошибка", f"Не удалось отобразить QR-код: {e}")

    return qr_base64, img


def display_qr_code(qr_base64, qr_label):
    try:
        base64.b64decode(qr_base64)
        qimage = QImage()
        qimage.loadFromData(BytesIO(base64.b64decode(qr_base64)).getvalue(), "PNG")
        qr_label.setPixmap(QPixmap.fromImage(qimage).scaled(200, 200, Qt.KeepAspectRatio))
        print(f"DEBUG: QR-код успешно отображён")
    except Exception as e:
        print(f"DEBUG: Ошибка отображения QR-кода: {e}")
        from PyQt5.QtWidgets import QMessageBox
        QMessageBox.critical(None, "Ошибка", f"Не удалось отобразить QR-код: {e}")
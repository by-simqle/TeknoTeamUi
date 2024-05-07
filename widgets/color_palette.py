from PyQt6.QtWidgets import QWidget, QVBoxLayout, QLabel, QSlider, QLineEdit, QPushButton
from PyQt6.QtCore import Qt
import cv2
import numpy as np


# Renk Seçici sınıfı
class ColorPicker(QWidget):
    def __init__(self):
        super().__init__()

        # hue değeri için slider ve değer label'i
        self.hue_slider = QSlider(Qt.Orientation.Horizontal)
        self.hue_slider.setRange(0, 359)  # 0-359 arasında değer alabilir (0-60(kırmızı))
        self.hue_slider.setValue(0)
        self.hue_slider.valueChanged.connect(self.update_color)
        self.hue_label = QLabel("Hue: 0")
        # saturation değeri için slider ve değer label'i
        self.saturation_slider = QSlider(Qt.Orientation.Horizontal)
        self.saturation_slider.setRange(0, 100)
        self.saturation_slider.setValue(100)
        self.saturation_slider.valueChanged.connect(self.update_color)
        self.saturation_label = QLabel("Saturation: 100")
        # value(brightness) değeri için slider ve değer label'i
        self.value_slider = QSlider(Qt.Orientation.Horizontal)
        self.value_slider.setRange(0, 100)
        self.value_slider.setValue(100)
        self.value_slider.valueChanged.connect(self.update_color)
        self.value_label = QLabel("Value: 100")

        # HSV kodlarını girebileceğiniz alan
        self.hsv_input = QLineEdit()
        self.hsv_input.textChanged.connect(self.update_color_from_input)

        self.enter_button = QPushButton("Enter")
        self.enter_button.clicked.connect(self.detect_color_from_input)

        # renk gösterici palet
        self.color_label = QLabel()
        self.color_label.setFixedSize(200, 200)
        self.color_label.setStyleSheet("background-color: black")

        # layout'a widget'ları buradan ekliyorsun
        layout = QVBoxLayout()
        layout.addWidget(self.hue_label)
        layout.addWidget(self.hue_slider)
        layout.addWidget(self.saturation_label)
        layout.addWidget(self.saturation_slider)
        layout.addWidget(self.value_label)
        layout.addWidget(self.value_slider)
        layout.addWidget(self.hsv_input)
        layout.addWidget(self.enter_button)
        layout.addWidget(self.color_label)

        self.setLayout(layout)
        self.setWindowTitle("HSV Renk Paleti")

    def update_color(self):
        # slider değerlerini alan kısım
        hue = self.hue_slider.value()
        saturation = self.saturation_slider.value() / 100
        value = self.value_slider.value() / 100

        # HSV değerlerini güncelleyen kısım
        self.hue_label.setText("Hue: " + str(hue))
        self.saturation_label.setText("Saturation: " + str(self.saturation_slider.value()))
        self.value_label.setText("Value: " + str(self.value_slider.value()))

        # HSV input değerlerini güncelleyen kısım
        self.hsv_input.setText(f"{hue},{saturation},{value}")

        # HSV den RGB ye çevirme
        c = value * saturation
        x = c * (1 - abs((hue / 60) % 2 - 1))
        m = value - c

        if 0 <= hue < 60:  # 0-60 arası kırmızı aralığı
            r, g, b = c, x, 0
        elif 60 <= hue < 120:  # 60-120 arası sarı aralığı
            r, g, b = x, c, 0
        elif 120 <= hue < 180:  # 120-180 arası yeşil aralığı
            r, g, b = 0, c, x
        elif 180 <= hue < 240:  # 180-240 arası cyan aralığı
            r, g, b = 0, x, c
        elif 240 <= hue < 300:  # 240-300 arası mavi aralığı
            r, g, b = x, 0, c
        else:  # 300-360 arası magenta aralığı
            r, g, b = c, 0, x

        # RGB değerlerini 0-255 aralığına çeviren kod
        self.color_label.setStyleSheet(f"background-color: rgb({(r + m) * 255},{(g + m) * 255},{(b + m) * 255})")

    # HSV değerleri manuel olarak girildiğinde rengi güncelleyen fonksiyon
    def update_color_from_input(self):
        # slider değerlerini alan kısım
        hue = self.hue_slider.value()
        saturation = self.saturation_slider.value() / 100
        value = self.value_slider.value() / 100

        # HSV input değerlerini güncelleyen kısım
        self.hsv_input.setText(f"{hue},{saturation},{value}")
        hsv_str = [x for x in self.hsv_input.text().split(',') if x != '']

        if len(hsv_str) != 3:
            return
        try:
            hue = int(hsv_str[0])
            saturation = float(hsv_str[1])
            value = float(hsv_str[2])
            if 0 <= hue <= 359 and 0 <= saturation <= 1 and 0 <= value <= 1:
                self.hue_slider.setValue(hue)
                self.saturation_slider.setValue(int(saturation * 100))
                self.value_slider.setValue(int(value * 100))
                self.update_color()
        except ValueError:
            pass

    def detect_color_from_input(self):
        hsv_str = self.hsv_input.text().split(',')
        if len(hsv_str) != 3:
            return
        try:
            hue = int(hsv_str[0])
            saturation = float(hsv_str[1])
            value = float(hsv_str[2])
            if 0 <= hue <= 359 and 0 <= saturation <= 1 and 0 <= value <= 1:
                self.detect_color((hue // 2, saturation * 255, value * 255))
        except ValueError:
            pass

    def detect_color(self, color):
        cap = cv2.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture video feed")
                break

            hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            lower_color = np.array([color[0] - 15, 100, 100])
            upper_color = np.array([color[0] + 15, 255, 255])
            mask = cv2.inRange(hsv_frame, lower_color, upper_color)

            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > 750:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            cv2.imshow("Renk Tespit", frame)
            cv2.waitKey(100)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()

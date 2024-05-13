from PyQt6.QtGui import QImage, QPixmap, QFont
from PyQt6.QtWidgets import QWidget, QVBoxLayout, QHBoxLayout, QLabel, QSlider, QLineEdit, QPushButton, QGridLayout
from PyQt6.QtCore import Qt, QThread, pyqtSignal
import cv2
import numpy as np
import sys


# Kamera işlemlerini gerçekleştiren thread sınıfı
class CameraThread(QThread):
    change_pixmap_signal = pyqtSignal(np.ndarray)

    def run(self):
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if ret:
                self.change_pixmap_signal.emit(frame)
            else:
                print("Failed to capture video feed")
                break
            self.msleep(100)
        cap.release()


# Renk Seçici sınıfı
class ColorPicker(QWidget):
    def __init__(self):
        super().__init__()

        # Kamera açık mı kapalı mı kontrolü
        self.camValue = False

        self.header = QFont()
        self.header.setBold(True)

        # Hue değeri için slider ve değer label'i
        self.hue_slider = QSlider(Qt.Orientation.Horizontal)
        self.hue_slider.setRange(0, 359)  # 0-359 arasında değer alabilir (0-60(kırmızı))
        self.hue_slider.setValue(0)
        self.hue_slider.valueChanged.connect(self.update_color)
        self.hue_label = QLabel("Hue:")
        self.hue_label_value = QLineEdit("0")
        self.hue_label_value.setFixedWidth(30)
        self.hue_label_value.setMaxLength(3)
        self.hue_label_value.textChanged.connect(self.update_color_from_input)

        # Saturation değeri için slider ve değer label'i
        self.saturation_slider = QSlider(Qt.Orientation.Horizontal)
        self.saturation_slider.setRange(0, 100)
        self.saturation_slider.setValue(100)
        self.saturation_slider.valueChanged.connect(self.update_color)
        self.saturation_label = QLabel("Saturation:")
        self.saturation_label_value = QLineEdit("100")
        self.saturation_label_value.setFixedWidth(30)
        self.hue_label_value.setMaxLength(3)
        self.saturation_label_value.textChanged.connect(self.update_color_from_input)

        # Value(brightness) değeri için slider ve değer label'i
        self.value_slider = QSlider(Qt.Orientation.Horizontal)
        self.value_slider.setRange(0, 100)
        self.value_slider.setValue(100)
        self.value_slider.valueChanged.connect(self.update_color)
        self.value_label = QLabel("Value:")
        self.value_label_value = QLineEdit("100")
        self.value_label_value.setFixedWidth(30)
        self.value_label_value.setMaxLength(3)
        self.value_label_value.textChanged.connect(self.update_color_from_input)

        # Renk gösterici palet
        self.color_label = QLabel()
        self.color_label.setFixedSize(200, 480)
        self.color_label.setStyleSheet("background-color: black")

        # Kamera label'i
        self.camera_label = QLabel()
        self.camera_label.setFixedSize(640, 480)
        self.camera_label.setStyleSheet("background-color: black")

        self.test_label = QLabel()
        self.test_label.setFixedSize(50, 50)
        self.test_label.setStyleSheet("background-color: purple")

        self.pil_durum = QLabel("Pil Durumu")
        self.pil_durum.setFont(self.header)
        self.gerilim = QLabel("Gerilim (V): ")
        self.gerilim_input = QLineEdit()

        self.sensor_verileri = QLabel("Sensor Verileri")
        self.sensor_verileri.setFont(self.header)
        self.basinc_seviyesi = QLabel("Basınç Seviyesi (kPa): ")
        self.basinc_seviyesi_input = QLineEdit()
        self.derinlik = QLabel("Derinlik (cm): ")
        self.derinlik_input = QLineEdit()
        self.cpu_sicaklik = QLabel("CPU Sıcaklık (°C): ")
        self.cpu_sicaklik_input = QLineEdit()
        self.sizinti = QLabel("Sızıntı: Tespit Edilmedi")
        self.guncelle = QPushButton("Güncelle")

        # Ana düzen
        main_layout = QHBoxLayout()
        content_layout = QGridLayout()
        palette_layout = QVBoxLayout()

        # Hue, saturation ve value değerlerinin bulunduğu layout
        hsv_layout = QHBoxLayout()
        hsv_layout.addWidget(self.hue_label)
        hsv_layout.addWidget(self.hue_label_value)
        hsv_layout.addWidget(self.hue_slider)
        hsv_layout.addWidget(self.saturation_label)
        hsv_layout.addWidget(self.saturation_label_value)
        hsv_layout.addWidget(self.saturation_slider)
        hsv_layout.addWidget(self.value_label)
        hsv_layout.addWidget(self.value_label_value)
        hsv_layout.addWidget(self.value_slider)

        # Layout 3
        color_label_layout = QHBoxLayout()
        color_label_layout.addWidget(self.color_label)
        color_label_layout.addWidget(self.camera_label)

        # Ana layout'a ekle
        palette_layout.addLayout(hsv_layout)
        palette_layout.addLayout(color_label_layout)

        pil_layout = QVBoxLayout()
        pil_layout_contents = QHBoxLayout()
        pil_layout_contents.addWidget(self.gerilim)
        pil_layout_contents.addWidget(self.gerilim_input)
        pil_layout.addWidget(self.pil_durum)
        pil_layout.addLayout(pil_layout_contents)

        sensor_layout = QVBoxLayout()
        basinc_layout_contents = QHBoxLayout()
        derinlik_layout_contents = QHBoxLayout()
        cpu_sicaklik_layout_contents = QHBoxLayout()
        basinc_layout_contents.addWidget(self.basinc_seviyesi)
        basinc_layout_contents.addWidget(self.basinc_seviyesi_input)
        derinlik_layout_contents.addWidget(self.derinlik)
        derinlik_layout_contents.addWidget(self.derinlik_input)
        cpu_sicaklik_layout_contents.addWidget(self.cpu_sicaklik)
        cpu_sicaklik_layout_contents.addWidget(self.cpu_sicaklik_input)
        sensor_layout.addWidget(self.sensor_verileri)
        sensor_layout.addLayout(basinc_layout_contents)
        sensor_layout.addLayout(derinlik_layout_contents)
        sensor_layout.addLayout(cpu_sicaklik_layout_contents)
        sensor_layout.addWidget(self.sizinti)
        sensor_layout.addWidget(self.guncelle)

        content_layout.addLayout(pil_layout, 0, 0, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignLeft)
        content_layout.addLayout(sensor_layout, 0, 1, alignment=Qt.AlignmentFlag.AlignTop | Qt.AlignmentFlag.AlignRight)

        # Layout 4
        main_layout.addLayout(palette_layout)
        main_layout.addLayout(content_layout)

        self.setLayout(main_layout)
        self.setWindowTitle("TeknoTeam Kontrol Paneli")

        # CameraThread örneği oluştur
        self.camera_thread = CameraThread()
        # Sinyal-slot bağlantısı yap
        self.camera_thread.change_pixmap_signal.connect(self.update_camera_image)
        # Thread'i başlat
        self.camera_thread.start()

    def update_color(self):
        # slider değerlerini alan kısım
        hue = self.hue_slider.value()
        saturation = self.saturation_slider.value() / 100
        value = self.value_slider.value() / 100

        # HSV değerlerini güncelleyen kısım
        self.hue_label_value.setText(str(hue))
        self.saturation_label_value.setText(str(self.saturation_slider.value()))
        self.value_label_value.setText(str(self.value_slider.value()))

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
        hue_str = self.hue_label_value.text()
        saturation_str = self.saturation_label_value.text()
        value_str = self.value_label_value.text()

        try:
            hue = int(hue_str)
            saturation = float(saturation_str)
            value = float(value_str)
            if 0 <= hue <= 359 and 0 <= saturation <= 100 and 0 <= value <= 100:
                self.hue_slider.setValue(hue)
                self.saturation_slider.setValue(int(saturation))
                self.value_slider.setValue(int(value))
                self.update_color()
        except ValueError:
            pass

    def detect_color_from_input(self):
        hsv_str = self.hsv_input.text().split(',')
        if len(hsv_str) != 3:
            return
        if self.camValue:  # Eğer kamera açıksa
            # Kamerayı kapat
            self.camValue = False
        else:
            try:
                hue = int(hsv_str[0])
                saturation = float(hsv_str[1])
                value = float(hsv_str[2])
                if 0 <= hue <= 359 and 0 <= saturation <= 1 and 0 <= value <= 1:
                    self.detect_color((hue // 2, saturation * 255, value * 255))
            except ValueError:
                pass

    def detect_color(self, color):
        if self.camValue:  # Eğer kamera açıksa
            # Kamerayı kapat
            self.camValue = False
        else:
            # Kamerayı aç
            self.camValue = True
            self.camera_thread.change_pixmap_signal.connect(self.update_camera_image)
            self.camera_thread.start()

    def update_camera_image(self, img):
        # Kameradan alınan görüntüyü güncelle
        img = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

        # Renk aralığı için HSV'ye dönüşüm yap
        hsv = cv2.cvtColor(img, cv2.COLOR_RGB2HSV)

        # Kullanıcı tarafından belirtilen renk değerlerini al
        hue = self.hue_slider.value() // 2
        saturation = self.saturation_slider.value()
        value = self.value_slider.value()

        # Renk aralığını belirle
        lower_color = np.array([hue - 10, saturation, value])
        upper_color = np.array([hue + 10, 255, 255])

        # Maskeleme yaparak renk aralığını tespit et
        mask = cv2.inRange(hsv, lower_color, upper_color)

        # Maske üzerinde konturları bul
        contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

        # Konturları çiz
        for contour in contours:
            area = cv2.contourArea(contour)
            if area > 750:
                x, y, w, h = cv2.boundingRect(contour)
                cv2.rectangle(img, (x, y), (x + w, y + h), (0, 255, 0), 2)

        # QImage'e dönüştür ve pixmap'e yükle
        h, w, ch = img.shape
        bytes_per_line = ch * w
        q_img = QImage(img.data, w, h, bytes_per_line, QImage.Format.Format_RGB888)
        self.camera_label.setPixmap(QPixmap.fromImage(q_img))
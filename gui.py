import sys
import cv2
from PyQt6.QtWidgets import QApplication, QWidget, QVBoxLayout, QPushButton, QColorDialog
from PyQt6.QtGui import QImage, QPixmap
from PyQt6.QtCore import Qt
import numpy as np

class ColorPicker(QWidget):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("HSV renk paleti")

        layout = QVBoxLayout()

        self.color_button = QPushButton("Select Color")
        self.color_button.clicked.connect(self.pick_color)
        layout.addWidget(self.color_button)

        self.setLayout(layout)

    def pick_color(self):
        color = QColorDialog.getColor()
        if color.isValid():
            color_rgb = color.getRgb()[:3]
            print("Selected color:", color_rgb)
            self.detect_color(color_rgb)

    def detect_color(self, color):
        cap = cv2.VideoCapture(0)

        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture video feed")
                break

            hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            lower_color = np.array([color[0] - 10, 100, 100])
            upper_color = np.array([color[0] + 10, 255, 255])
            mask = cv2.inRange(hsv_frame, lower_color, upper_color)

            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > 500:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)

            cv2.imshow("Color Detection", frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()


def main():
    app = QApplication(sys.argv)
    window = ColorPicker()
    window.show()
    sys.exit(app.exec())

if __name__ == "__main__":
    main()

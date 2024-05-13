from PyQt6.QtCore import QThread, pyqtSignal
import cv2
import numpy as np


class ColorDetectorThread(QThread):
    color_detected = pyqtSignal(np.ndarray)

    def __init__(self, color):
        super().__init__()
        self.color = color

    def run(self):
        cap = cv2.VideoCapture(0)
        while True:
            ret, frame = cap.read()
            if not ret:
                print("Failed to capture video feed")
                break

            hsv_frame = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)
            lower_color = np.array([self.color[0] - 15, 100, 100])
            upper_color = np.array([self.color[0] + 15, 255, 255])
            mask = cv2.inRange(hsv_frame, lower_color, upper_color)

            contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
            for contour in contours:
                area = cv2.contourArea(contour)
                if area > 750:
                    x, y, w, h = cv2.boundingRect(contour)
                    cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

            self.color_detected.emit(frame)
            self.msleep(100)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

        cap.release()
        cv2.destroyAllWindows()
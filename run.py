############################################
# HSV (Hue, Saturation, Value) Renk Seçici #
# 0-60 kırmızı aralık                      #
# 60-120 sarı aralık                       #
# 120-180 yeşil aralık                     #
# 180-240 cyan aralık                      #
# 240-300 mavi aralık                      #
# 300-360 magenta aralık                   #
# HSV değerlerini sliderlar ile seçerek    #
# RGB ye dönüştürülen renkleri             #
# gösteren bir uygulama                    #
# Nedim Talha Sal 6.05.2024                #
############################################
import sys
from PyQt6.QtWidgets import QApplication
from gui import ColorPicker
# paketler dahil edildi


# Uygulama Başlatma Kodu
if __name__ == "__main__":
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    picker = ColorPicker()
    picker.show()
    sys.exit(app.exec())

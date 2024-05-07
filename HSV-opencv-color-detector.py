import cv2
import numpy as np

delay_time = 100


def filter_contours(contours, min_area=100):
    # Belirli bir alan eşiğini aşan konturları filtrele
    filtered_contours = []
    for contour in contours:
        if cv2.contourArea(contour) > min_area:
            filtered_contours.append(contour)
    return filtered_contours


def color_detection(hue_range):
    cap = cv2.VideoCapture(0, cv2.CAP_DSHOW)

    while True:
        ret, frame = cap.read()
        hsv = cv2.cvtColor(frame, cv2.COLOR_BGR2HSV)

        print(cap.get(cv2.CAP_PROP_FPS))

        lower_color = np.array([hue_range[0], 50, 50])
        upper_color = np.array([hue_range[1], 255, 255])

        mask = cv2.inRange(hsv, lower_color, upper_color)
        res = cv2.bitwise_and(frame, frame, mask=mask)

        contours, _ = cv2.findContours(mask, cv2.RETR_TREE, cv2.CHAIN_APPROX_SIMPLE)

        # Kontur alanını filtrele
        filtered_contours = filter_contours(contours, min_area=500)

        for contour in filtered_contours:
            x, y, w, h = cv2.boundingRect(contour)
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 255, 0), 2)

        cv2.imshow('Original', frame)

        cv2.waitKey(delay_time)

        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    cap.release()
    cv2.destroyAllWindows()


if __name__ == "__main__":
    hue_range = (105, 135)
    color_detection(hue_range)

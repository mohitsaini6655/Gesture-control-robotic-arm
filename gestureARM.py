import os
os.environ['TF_CPP_MIN_LOG_LEVEL'] = '3'
import cv2
from cvzone.HandTrackingModule import HandDetector
import serial
import time

# Setup Serial communication with Arduino
arduino = serial.Serial(port='COM3', baudrate=9600, timeout=1)
time.sleep(1)

# Setup Camera
cap = cv2.VideoCapture(0)
cap.set(3, 1920)
cap.set(4, 1080)

# Setup Hand Detector
detector = HandDetector(detectionCon=0.5, maxHands=1)

# Function to map Y-coordinate to Servo angle
def map_angle(y, height):
    angle = int(180 - (y / height) * 180)
    return max(0, min(180, angle))

while True:
    success, img = cap.read()
    hands, img = detector.findHands(img, flipType=True, draw=True, imgColor=False)

    if hands:
        hand = hands[0]
        lmList = hand["lmList"]
        handType = hand["type"]

        if handType == "Right":
            height = img.shape[0]

            # y-axis is at index 2
            y_thumb = lmList[4][2]
            y_index = lmList[8][2]
            y_middle = lmList[12][2]
            y_ring = lmList[16][2]
            y_pinky = lmList[20][2]

            angles = [
                map_angle(y_thumb, height),
                map_angle(y_index, height),
                map_angle(y_middle, height),
                map_angle(y_ring, height),
                map_angle(y_pinky, height)
            ]

            data = ','.join(map(str, angles)) + '\n'
            print("Sending to Arduino:", data.strip())
            arduino.write(data.encode())
            time.sleep(0.02)  # 20 milliseconds delay

    cv2.imshow("Hand Tracking", img)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Release Resources
cap.release()
arduino.close()
cv2.destroyAllWindows()
import cv2
import numpy as np
from Dependencies import *
import serial
import time

# --- Setup ---
arduino = serial.Serial(port='COM4', baudrate=9600, timeout=1)
cap = cv2.VideoCapture(0)
time.sleep(2)  # wait for Arduino reset

# --- Main loop ---
while True:
    success, frame = cap.read()
    if not success:
        break

    # --- Mask object detection (color filter) ---
    lower = np.array([50, 25, 25])
    upper = np.array([75, 50, 50])
    mask = cv2.inRange(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB), lower, upper)
    transformed = cv2.bitwise_and(frame, frame, mask=mask)

    # --- Find largest contour ---
    contours, _ = cv2.findContours(mask, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)
    try:
        contour = max(contours, key=cv2.contourArea)
    except:
        contour = None

    # --- Calculate midpoint of bounding box ---
    x, y, w, h = cv2.boundingRect(contour)
    midPointx = int(x + (w / 2))
    midPointy = int(y + (h / 2))  # frame size 640x480

    # --- Map midpoint to servo angles ---
    servoX = int(remap(midPointx, 0, 640, 0, 180))
    servoY = int(remap(midPointy, 0, 480, 0, 180))

    # --- Send servo data to Arduino ---
    data = f"{servoX},{servoY}"
    response = send_data(data)
    print(response)

    # --- Draw marker + show frames ---
    cv2.circle(frame, (midPointx, midPointy), 1, (0, 0, 255), 10)
    cv2.imshow("cam", frame)

    # --- Exit on 'q' ---
    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

# --- Cleanup ---
cv2.destroyAllWindows()

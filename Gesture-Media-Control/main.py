import cv2
import pyautogui
from hand_detector import HandDetector
import time

cap = cv2.VideoCapture(0)

detector = HandDetector()

tipIds = [4, 8, 12, 16, 20]

last_action = 0


def fingersUp(lmList):

    fingers = []

    if lmList[4][1] < lmList[3][1]:
        fingers.append(1)
    else:
        fingers.append(0)

    for id in range(1,5):

        if lmList[tipIds[id]][2] < lmList[tipIds[id]-2][2]:
            fingers.append(1)
        else:
            fingers.append(0)

    return fingers


while True:

    success, img = cap.read()

    lmList, img = detector.findHands(img)

    if len(lmList) != 0:

        fingers = fingersUp(lmList)

        current_time = time.time()

        if current_time - last_action > 1:

            # Play / Pause
            if fingers == [0,0,0,0,0]:

                pyautogui.press("space")
                print("Play / Pause")

                last_action = current_time

            # Next
            elif fingers == [0,1,0,0,0]:

                pyautogui.press("right")
                print("Next")

                last_action = current_time

            # Previous
            elif fingers == [0,1,1,0,0]:

                pyautogui.press("left")
                print("Previous")

                last_action = current_time

            # Scroll Up
            elif fingers == [1,1,1,1,1]:

                pyautogui.scroll(300)
                print("Scroll Up")

                last_action = current_time

            # Scroll Down
            elif fingers == [0,0,0,0,1]:

                pyautogui.scroll(-300)
                print("Scroll Down")

                last_action = current_time


    cv2.imshow("Gesture Media Controller", img)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()
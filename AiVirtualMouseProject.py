import cv2
import numpy as np
import HandTrackingModule as htm
import time
import autopy

wCam, hCam = 640, 480
wScr, hScr = autopy.screen.size()
# print(wScr, hScr)

frameR = 100

cap = cv2.VideoCapture(0)
cap.set(3, wCam)
cap.set(4, hCam)

pTime = 0
plocX, plocY = 0,0
clocX, clocY = 0,0
smoothening = 7

detector = htm.handDetector(maxHands=1)

while True:
    # 1. Find hand landmarks
    success, img = cap.read()
    if success != True:
        break
    img = detector.findHands(img)
    lmList, bbox = detector.findPosition(img)
    
    # 2. Get the tip of the index and middle fingers
    if len(lmList) != 0:
        x1, y1 = lmList[8][1:]
        x2, y2 = lmList[12][1:]
        #print(x1, y1, x2, y2)
    
        # 3. Check which fingers are up
        fingers = detector.fingersUp()
        # print(fingers)

        cv2.rectangle(img, (frameR, frameR), (wCam-frameR, hCam-frameR), (255,0,255), 2)

        # 4. Only index Finger: MOving Mode
        if fingers[1] == 1 and fingers[2] == 0:
            # 5. Convert Corrdinates
            x3 = np.interp(x1, (frameR, wCam-frameR), (0,wScr))
            y3 = np.interp(y1, (frameR, hCam-frameR), (0,hScr))
            # 6. Smoothen Values
            clocX = plocX + (x3 - plocX) / smoothening
            clocY = plocY + (y3 - plocY) / smoothening
            # 7. Move mouse
            autopy.mouse.move(wScr-clocX, clocY)
            cv2.circle(img, (x1,y1), 14, (255,0,255), cv2.FILLED)
            plocX, plocY = clocX, clocY

        # 8. Both Idex and middle fingers are up then it is Clicking mode
        if fingers[1] == 1 and fingers[2] == 1:
            # 9. FInd the distance between fingers
            length, img, lineInfo = detector.findDistance(8,12,img)
            #print(length)

            #10. Click mouse if distance is short
            if length < 30:
                cv2.circle(img, (lineInfo[4], lineInfo[5]), 15, (0,255,0), cv2.FILLED)
                autopy.mouse.click()


    #11. Frame Rate
    cTime = time.time()
    fps = 1/(cTime - pTime)
    pTime = cTime
    cv2.putText(img, str(int(fps)), (20,50), cv2.FONT_HERSHEY_PLAIN, 3, (255,0,0), 3)

    #12. Display
    cv2.imshow("Image", img)

    if cv2.waitKey(25) & 0xFF == ord('p'):
        break

cap.release()
cv2.destroyAllWindows()



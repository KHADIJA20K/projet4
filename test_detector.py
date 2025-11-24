from holistic_detector import HolisticDetector
import cv2

detector = HolisticDetector()
cap = cv2.VideoCapture(0)

while True:
    ret, frame = cap.read()
    frame, results = detector.detect(frame)

    if results.face_landmarks:
        print("Face detected!")
    else:
        print("NO FACE!")

    cv2.imshow("TEST", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

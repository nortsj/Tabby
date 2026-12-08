import cv2

cam = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)

while True:
    ok, frame = cam.read()
    if not ok:
        print("Couldn't read a frame")
        break

    cv2.imshow("Tabby live camera", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cam.release()
cv2.destroyAllWindows()
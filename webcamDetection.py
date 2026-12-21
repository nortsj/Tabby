import cv2
import time
from pathlib import Path
import time

#global variables
cam = cv2.VideoCapture(0, cv2.CAP_AVFOUNDATION)
status_file = Path(__file__).resolve().parent.parent / "Web" / "status.txt"
DEVICE_NAME = input("Please enter your device name")

#motion settings
MOTION_PERCENT_THRESHOLD = 10.0
ALERT_COOLDOWN_SECONDS = 3.0

previous_grey = None
last_alert_time = 0.0

try:
    if not cam.isOpened():
        raise RuntimeError("Couldn't open the camera")

    while True:
        ok, frame = cam.read()
        if not ok:
            print("Couldn't read a frame")
            break

        #detect motion
        grey = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        grey = cv2.GaussianBlur(grey, (21, 21), 0)  

        if previous_grey is not None:
            difference = cv2.absdiff(previous_grey, grey)
            _, motion_mask = cv2.threshold(
                difference, 25, 255, cv2.THRESH_BINARY
            )

            changed_pixels = cv2.countNonZero(motion_mask)
            total_pixels = motion_mask.shape[0] * motion_mask.shape[1]
            changed_percent = (changed_pixels / total_pixels) * 100

            current_time = time.monotonic()
            cooldown_finished = (
                current_time - last_alert_time >= ALERT_COOLDOWN_SECONDS
            )

            if changed_percent >= MOTION_PERCENT_THRESHOLD and cooldown_finished:
                date = time.strftime("%d/%m/%Y %H:%M:%S")
                message = f"{DEVICE_NAME} @ {date}: Movement spotted!"
                print(message)

                status_file.write_text(message, encoding="utf-8")
                last_alert_time = current_time




        #loop camera feedback
        previous_grey = grey
#        cv2.imshow("Tabby live camera", frame)
#        if cv2.waitKey(1) & 0xFF == ord("q"):
#            break

finally:
    cam.release()
    stopped_at = time.strftime("%d/%m/%Y %H:%M:%S")
    status_file.write_text(
        f"{DEVICE_NAME}: Stopped @ {stopped_at}",
        encoding="utf-8")
#    cv2.destroyAllWindows()
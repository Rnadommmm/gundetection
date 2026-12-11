from pathlib import Path
import cv2
import imutils

BASE_DIR = Path(__file__).resolve().parent
cascade_path = BASE_DIR / "cascade.xml"

gun_cascade = cv2.CascadeClassifier(str(cascade_path))
if gun_cascade.empty():
    raise RuntimeError(f"Failed to load cascade from {cascade_path}")

camera = cv2.VideoCapture(0)
if not camera.isOpened():
    raise RuntimeError("Could not open camera.")

gun_exist = False

try:
    while True:
        ret, frame = camera.read()
        if not ret or frame is None:
            continue

        frame = imutils.resize(frame, width=500)
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        guns = gun_cascade.detectMultiScale(
            gray,
            scaleFactor=1.3,
            minNeighbors=5,
            minSize=(100, 100),
        )

        if len(guns) > 0:
            gun_exist = True

        for (x, y, w, h) in guns:
            cv2.rectangle(frame, (x, y), (x + w, y + h), (0, 0, 255), 2)

        cv2.imshow("Security Feed", frame)
        key = cv2.waitKey(1) & 0xFF
        if key == ord("q"):
            break
finally:
    camera.release()
    cv2.destroyAllWindows()

print("Gun detected!" if gun_exist else "No gun detected.")
import cv2
import time
import os

keep_running = True

def click_to_stop(event, x, y, flags, param):
    global keep_running
    if event == cv2.EVENT_LBUTTONDOWN:
        print(f"🖱️ Click detected at: x={x}, y={y}")

        if 0 <= x <= 120 and 0 <= y <= 50:
            print("🛑 STOP BUTTON TRIGGERED.")
            keep_running = False

face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
cap = cv2.VideoCapture(0)

cv2.namedWindow('AI Face Tracker')
cv2.setMouseCallback('AI Face Tracker', click_to_stop)

if not os.path.exists('captures'):
    os.makedirs('captures')

last_save_time = 0
cooldown_seconds = 5
detection_start_time = None 

print("System Active. Two ways to stop:")
print("1. Click the RED BUTTON on screen.")
print("2. Click the standard 'X' on the window bar.")

while keep_running:
    ret, frame = cap.read()
    if not ret:
        break

    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(
        gray, 
        scaleFactor=1.2, 
        minNeighbors=10, 
        minSize=(60, 60)
    )

    if len(faces) > 0:
        if detection_start_time is None:
            detection_start_time = time.time()
        
        elapsed_time = time.time() - detection_start_time

        for (x, y, w, h) in faces:
            # Yellow Phase
            if elapsed_time < 0.15:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 255), 2)
                cv2.putText(frame, "LOCKING...", (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 255), 2)
            # Green Phase
            else:
                cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
                
                current_time = time.time()
                if current_time - last_save_time > cooldown_seconds:
                    img_name = f"captures/face_detected_{int(current_time)}.jpg"
                    cv2.imwrite(img_name, frame)
                    print(f"📸 Captured: {img_name}")
                    last_save_time = current_time
                    cv2.rectangle(frame, (0, 0), (frame.shape[1], frame.shape[0]), (255, 255, 255), -1)
    else:
        detection_start_time = None


    cv2.rectangle(frame, (0, 0), (120, 50), (0, 0, 255), -1) 
    cv2.putText(frame, "STOP", (25, 35), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)

    cv2.imshow('AI Face Tracker', frame)

    if cv2.waitKey(30) & 0xFF == ord('q'):
        break

    try:
        if cv2.getWindowProperty('AI Face Tracker', cv2.WND_PROP_VISIBLE) < 1:
            print("❌ Window closed by user.")
            break
    except Exception:
        pass

cap.release()
cv2.destroyAllWindows()
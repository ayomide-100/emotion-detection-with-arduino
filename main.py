import time
import cv2
import serial
from deepface import DeepFace
from src.color_map import color_for_emotion
from src.emotion_map import EMOTION_MAP, map_emotion


# ----- configuration -----
CAM_INDEX = 0
FRAME_WIDTH, FRAME_HEIGHT = 640, 480
PROCESS_EVERY_N_FRAMES = 6
RESIZE_FOR_ANALYSIS = (320, 240)
DETECTOR_BACKEND = "opencv"
CONFIDENCE_THRESHOLD = 0.10
STABILITY_SECONDS = 5

# Arduino serial port (update COM port for Windows, /dev/ttyUSB0 for Linux, /dev/ttyACM0 for Mac/Linux)
ARDUINO_PORT = "COM3"
BAUD_RATE = 9600

def main():
    # Connect to Arduino
    try:
        arduino = serial.Serial(ARDUINO_PORT, BAUD_RATE, timeout=1)
        time.sleep(2)  # wait for Arduino reset
        print(f"Connected to Arduino on {ARDUINO_PORT}")
    except Exception as e:
        print(" Could not connect to Arduino:", e)
        arduino = None

    cap = cv2.VideoCapture(CAM_INDEX, cv2.CAP_DSHOW)
    if not cap.isOpened():
        print("Error: Could not open camera.")
        return

    cap.set(cv2.CAP_PROP_FRAME_WIDTH, FRAME_WIDTH)
    cap.set(cv2.CAP_PROP_FRAME_HEIGHT, FRAME_HEIGHT)

    print("Real-time Facial Emotion Detection (Happy, Neutral, Sad, Surprise)")
    print("Press 'q' to quit.")

    face_cascade = cv2.CascadeClassifier(
        cv2.data.haarcascades + "haarcascade_frontalface_default.xml"
    )

    last_detected = None
    stable_emotion = "other"
    stable_conf = 0.0
    stable_start_time = None

    frame_idx = 0
    t_fps = time.time()
    fps = 0.0

    while True:
        ok, frame = cap.read()
        if not ok:
            break

        frame = cv2.flip(frame, 1)
        draw = frame.copy()

        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
        faces = face_cascade.detectMultiScale(gray, 1.1, 4, minSize=(100, 100))

        if frame_idx % PROCESS_EVERY_N_FRAMES == 0:
            small = cv2.resize(frame, RESIZE_FOR_ANALYSIS)

            try:
                result = DeepFace.analyze(
                    img_path=small,
                    actions=["emotion"],
                    detector_backend=DETECTOR_BACKEND,
                    enforce_detection=False
                )
                if isinstance(result, list):
                    result = result[0]

                dom = (result.get("dominant_emotion") or "").lower().strip()
                emotions = result.get("emotion") or {}
                conf = float(emotions.get(dom, 0.0)) / 100.0

                print(f"[DEBUG] Dominant: {dom}, Conf: {conf:.2f}, All: {emotions}")

                mapped = map_emotion(dom)

                if mapped in ("happy", "neutral", "sad", "surprise") and conf >= CONFIDENCE_THRESHOLD:
                    if mapped == last_detected:
                        if stable_start_time is None:
                            stable_start_time = time.time()
                        elapsed = time.time() - stable_start_time
                        if elapsed >= STABILITY_SECONDS:
                            stable_emotion, stable_conf = mapped, conf
                            # send to Arduino
                            if arduino:
                                arduino.write((stable_emotion.upper() + "\n").encode())
                    else:
                        last_detected = mapped
                        stable_start_time = time.time()
                else:
                    last_detected = None
                    stable_start_time = None

            except Exception as e:
                print("Analyze error:", e)

        color = color_for_emotion(stable_emotion)
        for (x, y, w, h) in faces:
            cv2.rectangle(draw, (x, y), (x + w, y + h), color, 2)
            cv2.putText(
                draw,
                f"{stable_emotion.upper()} ({stable_conf:.2f})",
                (x, max(20, y - 10)),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.7,
                color,
                2,
            )

        panel = draw.copy()
        cv2.rectangle(panel, (10, 10), (350, 120), (0, 0, 0), -1)
        cv2.addWeighted(panel, 0.5, draw, 0.5, 0, draw)
        cv2.putText(draw, f"STABLE EMOTION: {stable_emotion.upper()}", (20, 45),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.8, (255, 255, 255), 2)
        cv2.putText(draw, f"CONF: {stable_conf:.2f}", (20, 80),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7, (255, 255, 255), 2)

        if frame_idx % 20 == 0:
            now = time.time()
            fps = 20.0 / max(1e-6, (now - t_fps))
            t_fps = now
        cv2.putText(draw, f"FPS: {fps:.1f}", (FRAME_WIDTH - 140, FRAME_HEIGHT - 12),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.6, (255, 255, 255), 2)

        cv2.imshow("Real-time Emotion Detection", draw)
        frame_idx += 1

        if cv2.waitKey(1) & 0xFF == ord("q"):
            break

    cap.release()
    cv2.destroyAllWindows()
    if arduino:
        arduino.close()

if __name__ == "__main__":
    main()

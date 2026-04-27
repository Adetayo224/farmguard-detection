from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time
import subprocess
import threading

# ── Load Model ────────────────────────────────────────────────────────────
print("Loading YOLOv11n model...")
model = YOLO("/home/samfred/farmguard/best.pt")
print("Model loaded!")

# ── Setup Camera ──────────────────────────────────────────────────────────
picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(
    main={"format": "RGB888", "size": (640, 480)}
))
picam2.start()
time.sleep(2)
print("Camera started! Press Q to quit.")

# ── Sound Deterrence ──────────────────────────────────────────────────────
def play_10khz():
    print("SOUND DETERRENCE ACTIVATED — 10kHz")
    process = subprocess.Popen(
        ["speaker-test", "-D", "plughw:2,0", "-t", "sine",
         "-f", "10000", "-c", "1", "-l", "1"],
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL
    )
    time.sleep(5)
    process.terminate()

# ── Tracking Variables ────────────────────────────────────────────────────
frame_count      = 0
fps_list         = []
total_detect     = 0
last_sound_time  = 0
cooldown_seconds = 10
detection_start  = None
response_times   = []

print("System ready! Press Q to quit.")
print("=" * 45)

# ── Main Loop ─────────────────────────────────────────────────────────────
while True:
    frame = picam2.capture_array()
    frame_count += 1

    if frame_count % 3 == 0:
        start    = time.time()
        results  = model(frame, conf=0.5, verbose=False)
        infer_ms = (time.time() - start) * 1000
        fps      = 1000 / infer_ms
        fps_list.append(fps)

        # Your working conversion
        annotated     = results[0].plot()
        annotated_bgr = cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR)

        # Overlay FPS
        cv2.putText(annotated_bgr,
                    f"FPS: {fps:.1f}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)

        # Overlay inference time
        cv2.putText(annotated_bgr,
                    f"Inference: {infer_ms:.1f} ms",
                    (10, 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 0), 2)

        num_detected = len(results[0].boxes)

        if num_detected > 0:
            total_detect += 1

            # Record detection start time
            if detection_start is None:
                detection_start = time.time()

            cv2.putText(annotated_bgr,
                        f"CATTLE DETECTED: {num_detected}",
                        (10, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                        (0, 0, 255), 2)

            cv2.putText(annotated_bgr,
                        "SOUND DETERRENCE ACTIVE",
                        (10, 135),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                        (0, 0, 255), 2)

            # Trigger sound with cooldown
            current_time = time.time()
            if current_time - last_sound_time > cooldown_seconds:
                threading.Thread(
                    target=play_10khz, daemon=True
                ).start()
                last_sound_time = current_time

            print(f"CATTLE DETECTED | Count: {num_detected} "
                  f"| FPS: {fps:.1f} | {infer_ms:.1f}ms")
            for i, box in enumerate(results[0].boxes):
                print(f"  Cow {i+1} — Confidence: {box.conf[0]:.2f}")

        else:
            # Record how long cattle stayed
            if detection_start is not None:
                response_time = time.time() - detection_start
                response_times.append(response_time)
                print(f"Cattle left after {response_time:.1f} seconds")
                detection_start = None

            print(f"Monitoring | FPS: {fps:.1f} | {infer_ms:.1f}ms")

        cv2.imshow("FarmGuard - YOLOv11n Detection", annotated_bgr)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# ── Cleanup ───────────────────────────────────────────────────────────────
picam2.stop()
cv2.destroyAllWindows()

# ── Final Research Summary ────────────────────────────────────────────────
print("\n======= FARMGUARD RESEARCH RESULTS =======")
if fps_list:
    avg_fps   = sum(fps_list) / len(fps_list)
    avg_infer = 1000 / avg_fps
    print(f"Average FPS:              {avg_fps:.2f}")
    print(f"Average Inference Time:   {avg_infer:.2f} ms")
    print(f"Total Frames Processed:   {len(fps_list)}")
    print(f"Total Cattle Detections:  {total_detect}")
if response_times:
    avg_response = sum(response_times) / len(response_times)
    print(f"Avg Cattle Response Time: {avg_response:.1f} seconds")
    print(f"Fastest Response:         {min(response_times):.1f} seconds")
print("==========================================")
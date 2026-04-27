from picamera2 import Picamera2
from ultralytics import YOLO
import cv2
import time

# Load model
print("Loading YOLOv11n model...")
model = YOLO("/home/samfred/farmguard/best.pt")
print("Model loaded!")

# Setup camera
picam2 = Picamera2()
picam2.configure(picam2.create_preview_configuration(
    main={"format": "RGB888", "size": (640, 480)}
))
picam2.start()
time.sleep(2)
print("Camera started! Press Q to quit.")

# Variables
frame_count  = 0
fps_list     = []
total_detect = 0

while True:
    frame = picam2.capture_array()
    frame_count += 1

    if frame_count % 3 == 0:
        start    = time.time()
        results  = model(frame, conf=0.5, verbose=False)
        infer_ms = (time.time() - start) * 1000
        fps      = 1000 / infer_ms
        fps_list.append(fps)

        annotated     = results[0].plot()
        annotated_bgr = cv2.cvtColor(annotated, cv2.COLOR_RGB2BGR)

        cv2.putText(annotated_bgr,
                    f"FPS: {fps:.1f}",
                    (10, 30),
                    cv2.FONT_HERSHEY_SIMPLEX, 1,
                    (0, 255, 0), 2)

        cv2.putText(annotated_bgr,
                    f"Inference: {infer_ms:.1f} ms",
                    (10, 65),
                    cv2.FONT_HERSHEY_SIMPLEX, 0.7,
                    (0, 255, 0), 2)

        num_detected = len(results[0].boxes)

        if num_detected > 0:
            total_detect += 1
            cv2.putText(annotated_bgr,
                        f"CATTLE DETECTED: {num_detected}",
                        (10, 100),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.8,
                        (0, 0, 255), 2)
            print(f"CATTLE DETECTED | Count: {num_detected} | FPS: {fps:.1f} | {infer_ms:.1f}ms")
        else:
            print(f"Monitoring | FPS: {fps:.1f} | {infer_ms:.1f}ms")

        cv2.imshow("FarmGuard - YOLOv11n Detection", annotated_bgr)

    if cv2.waitKey(1) & 0xFF == ord('q'):
        break

# Cleanup
picam2.stop()
cv2.destroyAllWindows()

if fps_list:
    avg_fps   = sum(fps_list) / len(fps_list)
    avg_infer = 1000 / avg_fps
    print("\n========== FARMGUARD RESULTS ==========")
    print(f"Average FPS:        {avg_fps:.2f}")
    print(f"Average Inference:  {avg_infer:.2f} ms")
    print(f"Total Detections:   {total_detect}")
    print(f"Frames Processed:   {len(fps_list)}")
    print("=======================================")
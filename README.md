# FarmGuard Agro Solutions
### Edge AI-Powered Cattle Intrusion Detection and Acoustic Deterrence System for Smallholder Farm Protection in Nigeria

![FarmGuard](https://img.shields.io/badge/FarmGuard-Agro%20Solutions-green)
![Python](https://img.shields.io/badge/Python-3.13-blue)
![YOLOv11n](https://img.shields.io/badge/Model-YOLOv11n-orange)
![Raspberry Pi](https://img.shields.io/badge/Hardware-Raspberry%20Pi%204-red)
![License](https://img.shields.io/badge/License-MIT-yellow)

---

## Overview

FarmGuard is an AI-powered IoT-based cattle intrusion detection and prevention 
system designed to protect smallholder farms in Nigeria and sub-Saharan Africa. 
The system detects cattle in real time using a YOLOv11n object detection model 
running on a Raspberry Pi 4, triggers a 10kHz acoustic deterrent, sends SMS 
alerts and automated calls to the farmer and law enforcement, and uploads 
intrusion evidence to the FarmGuard web platform.

Nigeria loses over $1.5 billion annually to cattle-related crop destruction. 
Over 8,000 lives were lost to farmer-herder conflicts between 2011 and 2021. 
FarmGuard was built to change that.

---

## Research Results

Three YOLO nano-variant models were trained and compared on a dataset of 
2,807 labeled cattle images:

| Model | mAP50 | Precision | Recall | Best Epoch |
|-------|-------|-----------|--------|------------|
| YOLOv8n | 0.9207 | 0.8986 | 0.8259 | 49/50 |
| **YOLOv11n** | **0.9270** | 0.8740 | **0.8580** | 47/50 |
| YOLOv12n | 0.9144 | 0.8653 | 0.8529 | 48/50 |

YOLOv11n was selected for deployment based on highest mAP50 and recall.

### Field Test Results on Raspberry Pi 4

| Parameter | Result |
|-----------|--------|
| Average FPS | 1.11 FPS |
| Average Inference Time | 900.68 ms |
| Avg Cattle Response Time | 2.2 seconds |
| Fastest Response | 1.0 second |
| Max Cattle Detected at Once | 30+ |
| SMS Alert Success Rate | 100% |
| Call Alert Success Rate | 100% |
| Autonomous Runtime (no sun) | 7.1 hours |

---

## Hardware Requirements

| Component | Specification |
|-----------|--------------|
| Raspberry Pi 4 Model B | 4GB RAM |
| CSI IR Night Vision Camera | OV5647 |
| A9 GSM/GPRS Module | Cellular alerts |
| PAM8403 Amplifier Module | Class D, 3W+3W |
| Horn Speaker | 30W, 8 ohm outdoor |
| Solar Panel | 5V 15W |
| Li-ion Battery Bank | 4 x 3.7V in parallel |
| 3.5mm Audio Jack | For speaker connection |

---

## Software Requirements

```bash
Python 3.13
ultralytics==8.4.41
picamera2
opencv-python
torch (CPU only)
```

---

## Installation

**Step 1 — Clone the repository:**
```bash
git clone https://github.com/Adetayo224/farmguard-detection.git
cd farmguard-detection
```

**Step 2 — Create virtual environment:**
```bash
python3 -m venv farmguard_env --system-site-packages
source farmguard_env/bin/activate
```

**Step 3 — Install dependencies:**
```bash
pip install torch torchvision --index-url https://download.pytorch.org/whl/cpu
pip install ultralytics --no-deps
pip install scipy ultralytics-thop polars
```

**Step 4 — Download the trained model:**

Download best.pt from the releases section and place it in:# FarmGuard Detection System
AI-powered cattle intrusion detection using YOLOv11n on Raspberry Pi 4.

## Features
- Real-time cattle detection using YOLOv11n
- 10kHz acoustic deterrence via PAM8403 amplifier
- SMS and automated call alerts via A9 GSM module
- Solar powered autonomous operation
- FarmGuard web platform integration

## Hardware
- Raspberry Pi 4 Model B
- IR Night Vision CSI Camera
- A9 GSM Module
- PAM8403 Amplifier + Horn Speaker
- Solar Power System

## Author
Adetayo Saka — FarmGuard Agro Solutions

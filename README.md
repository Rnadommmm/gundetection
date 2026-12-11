# gundetection
Python computer vision prototype for real-time weapon detection from a webcam stream with false-positive filtering.
# Weapon Detection Using Webcam

This Python script uses OpenCV and a Haar cascade XML file (`cascade.xml`) to watch a live webcam feed and try to detect weapons.

## Files in This Folder
- `weapondet.py` – Main Python script that opens the webcam and runs detection.
- `cascade.xml` – The trained Haar cascade file used for detection.
- `requirements.txt` – Python packages needed to run the script.

## How to Run It
1. Create a virtual environment and activate it.
2. Install the required packages:
   ```bash
   pip install -r requirements.txt

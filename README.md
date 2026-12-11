# Weapon Detection Using Webcam (`gundetection`)

Python computer vision prototype for real-time weapon detection from a webcam stream using OpenCV Haar cascades (`cascade.xml`), with brightness gating and consecutive-frame filtering to reduce false positives.

## Repository Structure
- `weapondet/weapondet.py` – Main Python script that opens the webcam and runs detection.
- `weapondet/cascade.xml` – Trained Haar cascade XML classifier used for detection.
- `requirements.txt` – Python packages needed to run the script.

## How to Run It

1. **Clone the repository and move into the project folder:**
   ```bash
   git clone [https://github.com/Rnadommmm/gundetection.git](https://github.com/Rnadommmm/gundetection.git)
   cd gundetection

# AR Marker-Based Augmented Reality Demo

This project is a simple Augmented Reality (AR) application developed as part of the Digital Image Processing course. It demonstrates how computer vision techniques can be used to detect markers in real-time and overlay 3D objects onto a live camera feed.

## 🎯 Project Goal

The goal of this project is to:
- Detect ArUco markers using a webcam feed
- Estimate the position and orientation of the marker in real time
- Overlay a virtual 3D cube and coordinate axes on top of the detected marker
- Demonstrate fundamental concepts of camera calibration, pose estimation, and projection in augmented reality

## 🧠 Concepts Used

- ArUco marker detection
- Camera calibration matrix (intrinsic parameters)
- Pose estimation (`solvePnP`)
- 3D projection (`projectPoints`)
- Real-time video processing with OpenCV

## 🛠️ Technologies

- Python
- OpenCV
- NumPy

## 📷 How It Works

1. The webcam captures live video frames.
2. The system detects ArUco markers in each frame.
3. The pose (rotation and translation) of each marker is estimated.
4. A virtual 3D cube and axes are projected onto the marker in real time.

## ▶️ How to Run

1. Install dependencies:
pip install opencv-python numpy

2. Run the application:
python main.py

3. Press ESC to exit the program.

## 📌 Notes

- Make sure your webcam is working properly.
- Good lighting improves marker detection accuracy.
- The camera calibration used here is a simplified placeholder for demonstration purposes.

## 🎓 Academic Context

This project was created for the Digital Image Processing course to demonstrate practical applications of computer vision and augmented reality techniques.

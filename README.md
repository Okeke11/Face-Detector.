# 👁️ AI Face Tracker & Security Cam

A lightweight, real-time computer vision application that turns your webcam into a smart security camera. Built with **Python** and **OpenCV**, this tool detects faces, tracks them, and automatically captures surveillance photos when a target is confirmed.

## 🚀 Features

* **Real-Time Detection:** Uses Haar Cascade classifiers to identify faces instantly.
* **Smart "Locking" System:** Implements a 0.5s verification timer (Yellow Box) before capturing to prevent false positives from rapid movement or shadows.
* **Auto-Capture:** Automatically saves images of detected faces to a local `captures/` folder.
* **Cooldown Logic:** Prevents spamming by enforcing a 5-second delay between snapshots.
* **Interactive UI:** Includes an on-screen "STOP" button and visual recording indicators.

## 🛠️ Installation

1.  **Clone the repository:**
    ```bash
    git clone [https://github.com/YOUR_USERNAME/face-tracker.git](https://github.com/YOUR_USERNAME/face-tracker.git)
    cd face-tracker
    ```

2.  **Install dependencies:**
    You only need OpenCV for this project.
    ```bash
    pip install opencv-python
    ```

## 💻 Usage

Run the script from your terminal:

```bash
python vision.py
```

Yellow Box: The AI is verifying the face (Locking Target...).

Green Box: Face confirmed. Photo taken.

**To Quit**: Click the Red STOP Button on the video feed or press the standard window 'X'.

**📂 Project Structure**
├── captures/          # Folder where surveillance photos are saved (ignored by Git)
├── vision.py          # Main application script
├── .gitignore         # Prevents uploading personal photos to GitHub
└── README.md          # Project documentation
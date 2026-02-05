# GestureMouse 🖐️🖱️

A contactless virtual mouse that uses hand gestures to control your computer cursor in real-time. Built with Computer Vision and Deep Learning.

![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![OpenCV](https://img.shields.io/badge/OpenCV-4.x-green.svg)
![MediaPipe](https://img.shields.io/badge/MediaPipe-Hands-orange.svg)

## ✨ Features

- **Real-time Hand Tracking** - Uses MediaPipe's hand landmark detection
- **Cursor Movement** - Move cursor by pointing with index finger
- **Click Detection** - Perform clicks by bringing index and middle fingers together
- **Smooth Movement** - Implements smoothing algorithm for precise cursor control
- **FPS Display** - Shows real-time frame rate

## 🎯 How It Works

| Gesture | Action |
|---------|--------|
| ☝️ Index finger up (alone) | Move cursor |
| ✌️ Index + Middle fingers up (close together) | Left click |

## 🛠️ Tech Stack

- **OpenCV** - Video capture and image processing
- **MediaPipe** - Hand landmark detection (21 points)
- **AutoPy** - System mouse control
- **NumPy** - Coordinate interpolation and calculations

## 📦 Installation

1. Clone the repository:
```bash
git clone https://github.com/yourusername/GestureMouse.git
cd GestureMouse
```

2. Create and activate virtual environment:
```bash
python -m venv myenv
myenv\Scripts\activate  # Windows
# source myenv/bin/activate  # Linux/Mac
```

3. Install dependencies:
```bash
pip install opencv-python mediapipe autopy numpy
```

## 🚀 Usage

Run the main application:
```bash
python AiVirtualMouseProject.py
```

**Controls:**
- Press `P` to exit the application
- Ensure good lighting for better hand detection
- Keep hand within the purple rectangular frame

## 📁 Project Structure

```
GestureMouse/
├── AiVirtualMouseProject.py  # Main application
├── HandTrackingModule.py     # Hand detection module
├── README.md
├── .gitignore
└── myenv/                    # Virtual environment
```

## ⚙️ Configuration

You can adjust these parameters in `AiVirtualMouseProject.py`:

| Parameter | Default | Description |
|-----------|---------|-------------|
| `wCam, hCam` | 640, 480 | Camera resolution |
| `frameR` | 100 | Frame reduction for movement area |
| `smoothening` | 7 | Cursor smoothing factor |

## 🤝 Contributing

Contributions are welcome! Feel free to open issues or submit pull requests.

## 📄 License

This project is open source and available under the [MIT License](LICENSE).

## 🙏 Acknowledgements

- [MediaPipe](https://mediapipe.dev/) for the hand tracking solution
- [OpenCV](https://opencv.org/) for computer vision capabilities

# Ascii-Pixel

Turn a video into a real-time ASCII animation with OpenCV.

## Features

- Monochrome or original-colour ASCII rendering
- Adjustable character resolution and font size
- Custom character ramps
- Automatic video aspect ratio calculation
- Keyboard controls

## Requirements

- Python 3.10+
- OpenCV

## Run locally

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
python ascii_video.py eye.mp4
```

Examples:

```powershell
python ascii_video.py eye.mp4 --colour
python ascii_video.py eye.mp4 --columns 180 --font-size 8
python ascii_video.py eye.mp4 --characters "@%#*+=-:. "
```

Press `Esc` or `Q` to stop playback.

# Ascii_Pixel
Real-time colored ASCII video renderer in Python using OpenCV and NumPy—transforms video frames into glowing ASCII art frame by frame. Topics: python ascii-art opencv numpy creative-coding computer-vision video-processing ascii-video
# Ascii_Pixel

A Python creative-coding project that converts video footage into real-time, colored ASCII art using **OpenCV** and **NumPy**. Each video frame is resized into a character grid, mapped to ASCII characters by brightness, and rendered onto a black canvas using the original pixel colors.

## Features

- **Real-time color ASCII rendering** — preserves each pixel's RGB color instead of plain monochrome text
- **Frame-rate pacing** — matches playback timing to the input video's FPS using `time.perf_counter()` (falls back to 30 FPS if metadata is missing)
- **Resizable output window** — launches in a `"Colorful ASCII Video"` OpenCV window
- **Multi-threaded OpenCV processing** — uses `cv2.setNumThreads` based on available CPU cores
- **Simple configuration** — customize input file, column width, character ramp, and font size directly in the script

## Project Structure

```text
Ascii_Pixel/
├── assets/             # Project media assets
├── color_video.py      # Companion video script
├── colour_eye.py       # Main colored ASCII video renderer
├── eye.mp4             # Input video file
├── README.md           # Project documentation
└── requirements.txt    # Python dependencies
```

## Requirements

- Python 3
- `opencv-python` (`cv2`)
- `numpy`

## Setup & Usage

1. Create and activate a virtual environment (optional, recommended):

   **Windows (Command Prompt / PowerShell):**
   ```bash
   python -m venv .venv
   .venv\Scripts\activate
   ```

   **macOS / Linux:**
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
   *(Or install directly with `pip install opencv-python numpy`.)*

3. Run the script (make sure `eye.mp4` is in the same directory as `colour_eye.py`):
   ```bash
   python colour_eye.py
   ```

4. **Controls:** Press **`Esc`** or **`Q`** to close the video window.

## Customization

Edit the constants at the top of `colour_eye.py`:

- `VIDEO_PATH` — path/filename of the input video (defaults to `eye.mp4` beside the script)
- `COLS` — horizontal character resolution (higher values add detail but require more processing)
- `ASCII_CHARS` — character ramp ordered from dark to bright
- `FONT_SIZE` — rendered cell scale for each character on the canvas

## How It Works

1. Reads frames sequentially from `eye.mp4` with `cv2.VideoCapture`.
2. Resizes each frame to `(COLS, rows)` using `cv2.INTER_AREA`.
3. Converts the resized frame to grayscale to choose an ASCII character for each cell based on pixel intensity.
4. Draws every non-space character onto a black NumPy canvas via `cv2.putText` (`cv2.FONT_HERSHEY_PLAIN`, anti-aliased with `cv2.LINE_AA`) using the corresponding pixel's color.
5. Displays each frame with `cv2.imshow` and sleeps just enough to stay aligned with the source frame rate.

## License

Add a license of your choice (e.g., MIT) before publishing if you want others to reuse or modify the code.

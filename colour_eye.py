
import sys
import time
from pathlib import Path

import cv2 # pyright: ignore[reportMissingImports]
import numpy as np # pyright: ignore[reportMissingImports]


VIDEO_PATH = Path(__file__).resolve().with_name("eye.mp4")
COLS = 80
ASCII_CHARS = " .:-=+*#%@"
FONT_SIZE = 8


def main():
    cv2.setNumThreads(max(1, cv2.getNumberOfCPUs()))

    cap = cv2.VideoCapture(str(VIDEO_PATH))
    if not cap.isOpened():
        print(f"Cannot open video: {VIDEO_PATH}", file=sys.stderr)
        return 1

    ret, frame = cap.read()
    if not ret:
        cap.release()
        print("No video frames!", file=sys.stderr)
        return 1

    fps = cap.get(cv2.CAP_PROP_FPS)
    if fps <= 0:
        fps = 30

    h, w = frame.shape[:2]
    rows = max(10, int(COLS * h / w))
    cell_width = FONT_SIZE
    cell_height = int(FONT_SIZE * 1.25)
    canvas_height = rows * cell_height
    canvas_width = COLS * cell_width
    max_index = len(ASCII_CHARS) - 1

    window_name = "Colorful ASCII Video"
    cv2.namedWindow(window_name, cv2.WINDOW_NORMAL)
    display_width = min(canvas_width, 720)
    display_height = min(
        canvas_height,
        int(display_width * canvas_height / canvas_width),
    )
    cv2.resizeWindow(window_name, display_width, display_height)

    while ret:
        frame_start = time.perf_counter()
        small = cv2.resize(
            frame,
            (COLS, rows),
            interpolation=cv2.INTER_AREA,
        )
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        canvas = np.zeros((canvas_height, canvas_width, 3), dtype=np.uint8)

        for y in range(rows):
            for x in range(COLS):
                index = round(int(gray[y, x]) / 255 * max_index)
                char = ASCII_CHARS[index]
                if char != " ":
                    r, g, b = rgb[y, x]
                    cv2.putText(
                        canvas,
                        char,
                        (x * cell_width, (y + 1) * cell_height - 1),
                        cv2.FONT_HERSHEY_PLAIN,
                        0.6,
                        (int(b), int(g), int(r)),
                        1,
                        cv2.LINE_4,
                    )

        cv2.imshow(window_name, canvas)
        elapsed_ms = (time.perf_counter() - frame_start) * 1000
        delay = max(1, round(1000 / fps - elapsed_ms))
        key = cv2.waitKey(delay) & 0xFF
        if key in (27, ord("q"), ord("Q")):
            break

        ret, frame = cap.read()

    cap.release()
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
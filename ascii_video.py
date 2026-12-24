import argparse
import sys
from pathlib import Path

import cv2
import numpy as np


ASCII_CHARS = " .:-=+*#%@"


def parse_args():
    parser = argparse.ArgumentParser(
        description="Play a video as a real-time ASCII animation."
    )
    parser.add_argument(
        "video",
        nargs="?",
        default="eye.mp4",
        help="Path to the video file (default: eye.mp4)",
    )
    parser.add_argument(
        "--columns",
        "-c",
        type=int,
        default=140,
        help="Number of characters across the frame (default: 140)",
    )
    parser.add_argument(
        "--colour",
        "--color",
        action="store_true",
        help="Preserve the original RGB colours",
    )
    parser.add_argument(
        "--characters",
        default=ASCII_CHARS,
        help="Characters used from darkest to brightest",
    )
    parser.add_argument(
        "--font-size",
        type=int,
        default=10,
        help="Character scale (default: 10)",
    )
    return parser.parse_args()


def main():
    args = parse_args()
    video_path = Path(args.video)

    if not video_path.is_file():
        print(f"Error: video not found: {video_path}", file=sys.stderr)
        return 1
    if args.columns < 20:
        print("Error: --columns must be at least 20", file=sys.stderr)
        return 1
    if len(args.characters) < 2:
        print("Error: --characters must contain at least two characters", file=sys.stderr)
        return 1

    capture = cv2.VideoCapture(str(video_path))
    if not capture.isOpened():
        print(f"Error: cannot open video: {video_path}", file=sys.stderr)
        return 1

    fps = capture.get(cv2.CAP_PROP_FPS)
    fps = fps if fps > 0 else 30

    ok, frame = capture.read()
    if not ok:
        capture.release()
        print("Error: video contains no readable frames", file=sys.stderr)
        return 1

    height, width = frame.shape[:2]
    cell_width = args.font_size
    cell_height = int(args.font_size * 1.25)
    rows = max(10, int(args.columns * height / width))
    output_width = args.columns * cell_width
    output_height = rows * cell_height
    max_char_index = len(args.characters) - 1

    running = True
    while running:
        if not ok:
            break

        small = cv2.resize(
            frame,
            (args.columns, rows),
            interpolation=cv2.INTER_AREA,
        )
        gray = cv2.cvtColor(small, cv2.COLOR_BGR2GRAY)
        rgb = cv2.cvtColor(small, cv2.COLOR_BGR2RGB)

        canvas = np.zeros((output_height, output_width, 3), dtype=np.uint8)
        for y in range(rows):
            for x in range(args.columns):
                brightness = int(gray[y, x])
                character = args.characters[
                    round(brightness / 255 * max_char_index)
                ]
                if character == " ":
                    continue

                colour = (
                    tuple(int(value) for value in rgb[y, x][::-1])
                    if args.colour
                    else (255, 255, 255)
                )
                cv2.putText(
                    canvas,
                    character,
                    (x * cell_width, (y + 1) * cell_height - 1),
                    cv2.FONT_HERSHEY_PLAIN,
                    max(0.5, args.font_size / 10),
                    colour,
                    1,
                    cv2.LINE_AA,
                )

        cv2.imshow("Ascii-Pixel", canvas)
        delay = max(1, int(1000 / fps))
        key = cv2.waitKey(delay) & 0xFF
        if key in (27, ord("q"), ord("Q")):
            running = False
            break
        ok, frame = capture.read()

    capture.release()
    cv2.destroyAllWindows()
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

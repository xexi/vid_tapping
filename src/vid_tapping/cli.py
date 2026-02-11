from __future__ import annotations

import argparse
import time
from pathlib import Path

from vid_tapping.backends import get_backend
from vid_tapping.writer import save_frames


def main(argv: list[str] | None = None) -> None:
    parser = argparse.ArgumentParser(
        prog="vid-tapping",
        description="Extract frames from a video at a given FPS.",
    )
    parser.add_argument("video", help="Path to input video file")
    parser.add_argument(
        "-o",
        "--output-dir",
        default=None,
        help="Output directory (default: ./<video_stem>_frames/)",
    )
    parser.add_argument(
        "--fps", type=float, default=1.0, help="Frames per second to extract (default: 1.0)"
    )
    parser.add_argument(
        "--format",
        choices=["jpg", "png"],
        default="jpg",
        help="Output image format (default: jpg)",
    )
    parser.add_argument(
        "--quality", type=int, default=95, help="JPEG quality 1-100 (default: 95)"
    )
    parser.add_argument(
        "--backend",
        choices=["decord"],
        default="decord",
        help="Extraction backend (default: decord)",
    )
    args = parser.parse_args(argv)

    video_path = Path(args.video)
    if not video_path.is_file():
        parser.error(f"Video file not found: {video_path}")

    output_dir = args.output_dir or f"./{video_path.stem}_frames"

    backend = get_backend(args.backend)

    # Extract frames
    t0 = time.perf_counter()
    info, frames = backend.extract_frames(str(video_path), args.fps)
    t_extract = time.perf_counter() - t0

    print(f"Video: {video_path.name} ({info.width}x{info.height}, "
          f"{info.fps:.2f} fps, {info.total_frames} frames)")
    print(f"Extracted {frames.shape[0]} frames at {args.fps} fps "
          f"in {t_extract:.2f}s")

    # Save frames
    t0 = time.perf_counter()
    paths = save_frames(
        frames,
        output_dir=output_dir,
        fps=args.fps,
        fmt=args.format,
        quality=args.quality,
    )
    t_save = time.perf_counter() - t0

    print(f"Saved {len(paths)} frames to {output_dir}/ in {t_save:.2f}s")


if __name__ == "__main__":
    main()

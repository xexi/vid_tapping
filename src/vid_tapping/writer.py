from __future__ import annotations

from pathlib import Path

from numpy.typing import NDArray
from PIL import Image


def _timestamp(seconds: float) -> str:
    """Format seconds as HH:MM:SS or HH:MM:SS.fff when fractional."""
    h = int(seconds // 3600)
    m = int((seconds % 3600) // 60)
    s = seconds % 60

    if s == int(s):
        return f"{h:02d}:{m:02d}:{int(s):02d}"
    return f"{h:02d}:{m:02d}:{s:06.3f}"


def save_frames(
    frames: NDArray,
    output_dir: str | Path,
    fps: float,
    fmt: str = "jpg",
    quality: int = 95,
) -> list[Path]:
    """Save an (N, H, W, 3) RGB uint8 array as image files.

    Filenames use timestamp format: 00:00:01.jpg, 00:00:02.jpg, etc.
    Returns the list of written file paths.
    """
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    ext = "jpg" if fmt.lower() in ("jpg", "jpeg") else "png"
    paths: list[Path] = []

    for i in range(frames.shape[0]):
        img = Image.fromarray(frames[i])
        ts = _timestamp(i / fps)
        path = output_dir / f"{ts}.{ext}"

        if ext == "jpg":
            img.save(path, quality=quality)
        else:
            img.save(path)

        paths.append(path)

    return paths

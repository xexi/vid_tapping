from __future__ import annotations

from dataclasses import dataclass
from typing import Protocol

from numpy.typing import NDArray


@dataclass(frozen=True)
class VideoInfo:
    total_frames: int
    fps: float
    width: int
    height: int


class FrameExtractor(Protocol):
    def extract_frames(
        self, video_path: str, fps: float
    ) -> tuple[VideoInfo, NDArray]:
        """Extract frames from a video at the given FPS.

        Returns (info, frames) where frames is an (N, H, W, 3) RGB uint8 array.
        """
        ...

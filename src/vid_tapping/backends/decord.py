from __future__ import annotations

import numpy as np
from decord import VideoReader, cpu
from numpy.typing import NDArray

from vid_tapping.backends.base import VideoInfo


class DecordExtractor:
    def extract_frames(
        self, video_path: str, fps: float
    ) -> tuple[VideoInfo, NDArray]:
        vr = VideoReader(video_path, ctx=cpu(0))
        source_fps = vr.get_avg_fps()
        total_frames = len(vr)
        h, w, _ = vr[0].shape

        info = VideoInfo(
            total_frames=total_frames,
            fps=source_fps,
            width=w,
            height=h,
        )

        step = source_fps / fps
        indices = [int(i * step) for i in range(int(total_frames / step))]
        # Clamp to valid range
        indices = [min(i, total_frames - 1) for i in indices]

        frames: NDArray = vr.get_batch(indices).asnumpy()
        return info, frames

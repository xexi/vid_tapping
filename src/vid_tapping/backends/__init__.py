from __future__ import annotations

from vid_tapping.backends.base import FrameExtractor


def get_backend(name: str = "decord") -> FrameExtractor:
    """Return a FrameExtractor instance by backend name."""
    if name == "decord":
        from vid_tapping.backends.decord import DecordExtractor

        return DecordExtractor()

    raise ValueError(f"Unknown backend: {name!r}. Available: decord")

# vid-tapping

Extract frames from video at a specified FPS.

## Quick Start

```bash
# Install
uv sync

# Extract 1 frame per second (default)
uv run vid-tapping video.mp4

# Output goes to ./video_frames/
```

## Usage

```bash
vid-tapping video.mp4 [options]
```

| Option | Default | Description |
|---|---|---|
| `-o, --output-dir` | `./<video_stem>_frames/` | Output directory |
| `--fps` | `1.0` | Frames per second to extract |
| `--format` | `jpg` | Output format (`jpg` or `png`) |
| `--quality` | `95` | JPEG quality (1-100) |
| `--backend` | `decord` | Extraction backend |

## Examples

```bash
# Extract at 2 fps as PNG
uv run vid-tapping video.mp4 --fps 2 --format png

# Custom output directory
uv run vid-tapping video.mp4 -o ./output

# Lower quality JPEG for smaller files
uv run vid-tapping video.mp4 --quality 70
```

Output files use timestamp names: `00:00:00.jpg`, `00:00:01.jpg`, `00:00:02.jpg`, ...

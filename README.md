# Drone Footage Toolkit

无人机素材批量处理 CLI — 裁剪、缩放、去抖、飞行日志生成字幕。

## Features

- **batch preprocess** — 16:9 → 9:16 crop, scale to 1080×1920, trim
- **stabilize** — two-pass vidstabdetect + vidstabtransform (FFmpeg)
- **SRT from flight logs** — DJI / ArduPilot / PX4 log → timestamped subtitles
- **quality presets** — high / medium / preview

## Install

```bash
git clone https://github.com/Takiku1/drone-footage-toolkit.git
cd drone-footage-toolkit
pip install -e .
```

Requires FFmpeg on system PATH.

## Quick Start

```bash
drone-toolkit preprocess --input-dir ./raw --output-dir ./processed --mode crop-9-16
drone-toolkit stabilize --input shaky.mp4 --output smooth.mp4
drone-toolkit srt --log flight.csv --output subtitles.srt --format dji
```

## License

MIT — Yu Jiachang, SZTU Drone Studio

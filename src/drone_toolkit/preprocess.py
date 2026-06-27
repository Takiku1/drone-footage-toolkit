"""FFmpeg batch preprocessor for drone footage"""
import subprocess, os

QUALITY_PRESETS = {"high": {"crf": "18", "preset": "slow"}, "medium": {"crf": "23", "preset": "medium"}, "preview": {"crf": "30", "preset": "ultrafast"}}
VIDEO_EXTS = {".mp4", ".mov", ".avi", ".mkv", ".m4v", ".webm"}

def find_videos(input_dir):
    videos = []
    for root, _, files in os.walk(input_dir):
        for f in files:
            if os.path.splitext(f)[1].lower() in VIDEO_EXTS:
                videos.append(os.path.join(root, f))
    return sorted(videos)

def run_ffmpeg(cmd, label=""):
    print(f"  {label}")
    try:
        subprocess.run(cmd, check=True, capture_output=True, text=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"  [FAIL] {e.stderr[-200:] if e.stderr else ''}")
        return False

def preprocess_one(input_path, output_path, mode, quality):
    q = QUALITY_PRESETS.get(quality, QUALITY_PRESETS["medium"])
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    if mode == "crop-9-16":
        vf = "crop=ih*0.5625:ih,scale=1080:1920"
        cmd = ["ffmpeg", "-y", "-i", input_path, "-vf", vf, "-c:v", "libx264", "-preset", q["preset"], "-crf", q["crf"], "-c:a", "aac", output_path]
    elif mode == "scale-fit":
        vf = "scale=1080:1920:force_original_aspect_ratio=decrease,pad=1080:1920:(ow-iw)/2:(oh-ih)/2"
        cmd = ["ffmpeg", "-y", "-i", input_path, "-vf", vf, "-c:v", "libx264", "-preset", q["preset"], "-crf", q["crf"], "-c:a", "aac", output_path]
    elif mode == "trim":
        cmd = ["ffmpeg", "-y", "-i", input_path, "-c:v", "libx264", "-preset", q["preset"], "-crf", q["crf"], "-c:a", "aac", output_path]
    elif mode == "noop":
        cmd = ["ffmpeg", "-y", "-i", input_path, "-c", "copy", output_path]
    else:
        return False
    return run_ffmpeg(cmd, os.path.basename(input_path))

def run_preprocess(input_dir, output_dir, mode, quality):
    videos = find_videos(input_dir)
    if not videos:
        print(f"No video files found in {input_dir}")
        return
    print(f"Found {len(videos)} video(s) | Mode: {mode} | Quality: {quality}")
    ok = 0
    for v in videos:
        rel = os.path.relpath(v, input_dir)
        out = os.path.join(output_dir, os.path.splitext(rel)[0] + ".mp4")
        if preprocess_one(v, out, mode, quality):
            ok += 1
    print(f"Done: {ok}/{len(videos)} succeeded")

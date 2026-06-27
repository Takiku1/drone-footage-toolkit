"""Video stabilization via FFmpeg vidstabdetect"""
import subprocess, os, tempfile

def run_stabilize(input_path, output_path):
    print(f"Stabilizing: {os.path.basename(input_path)}")
    with tempfile.NamedTemporaryFile(suffix=".trf", delete=False) as tf:
        trf_file = tf.name
    try:
        print("  Phase 1/2: Detecting motion...")
        subprocess.run(["ffmpeg", "-y", "-i", input_path, "-vf", "vidstabdetect=shakiness=5:accuracy=15:result=" + trf_file, "-f", "null", "-"], check=True, capture_output=True)
        print("  Phase 2/2: Applying stabilization...")
        subprocess.run(["ffmpeg", "-y", "-i", input_path, "-vf", f"vidstabtransform=input={trf_file}:smoothing=10:crop=black", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-c:a", "aac", output_path], check=True, capture_output=True)
        print(f"  [OK] -> {os.path.basename(output_path)}")
    except subprocess.CalledProcessError as e:
        print(f"  [FAIL] {e.stderr[-200:] if e.stderr else 'unknown'}")
        raise
    finally:
        if os.path.exists(trf_file):
            os.unlink(trf_file)

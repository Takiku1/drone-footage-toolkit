"""Flight log -> SRT subtitle generator (DJI/ArduPilot/PX4)"""
import csv, os
from datetime import timedelta

def parse_dji_log(log_path):
    events = []
    with open(log_path, "r", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            t = float(row.get("time", row.get("Time", 0)))
            alt = float(row.get("altitude", row.get("Altitude", 0)))
            lat = float(row.get("latitude", row.get("Latitude", 0)))
            lon = float(row.get("longitude", row.get("Longitude", 0)))
            events.append({"start_ms": int(t * 1000), "alt": alt, "lat": lat, "lon": lon})
    return events

def parse_ardupilot_log(log_path):
    events = []
    with open(log_path, "r", encoding="utf-8") as fh:
        for line in fh:
            if line.startswith("GPS,"):
                parts = line.strip().split(",")
                try:
                    events.append({"start_ms": int(float(parts[1]) * 1000), "alt": float(parts[4]) if len(parts) > 4 else 0, "lat": float(parts[2]) if len(parts) > 2 else 0, "lon": float(parts[3]) if len(parts) > 3 else 0})
                except (ValueError, IndexError):
                    continue
    return events

def parse_px4_log(log_path):
    events = []
    with open(log_path, "r", encoding="utf-8") as fh:
        for row in csv.DictReader(fh):
            try:
                t = float(row.get("timestamp", 0)) / 1e6
                alt = float(row.get("alt", row.get("z", 0)))
                events.append({"start_ms": int(t * 1000), "alt": alt, "lat": 0, "lon": 0})
            except (ValueError, KeyError):
                continue
    return events

PARSERS = {"dji": parse_dji_log, "ardupilot": parse_ardupilot_log, "px4": parse_px4_log}

def ms_to_srt_time(ms):
    td = timedelta(milliseconds=ms)
    total_sec = int(td.total_seconds())
    h, m = divmod(total_sec, 3600)
    m, s = divmod(m, 60)
    return f"{h:02d}:{m:02d}:{s:02d},{ms % 1000:03d}"

def events_to_srt(events, interval_ms=2000):
    lines = []
    for i, ev in enumerate(events):
        t_start = ev["start_ms"]
        t_end = t_start + interval_ms
        text = f"Altitude: {ev['alt']:.1f}m  "
        if ev.get("lat") and ev.get("lon"):
            text += f"({ev['lat']:.4f}, {ev['lon']:.4f})"
        lines.extend([str(i + 1), f"{ms_to_srt_time(t_start)} --> {ms_to_srt_time(t_end)}", text, ""])
    return "\n".join(lines)

def generate_srt(log_path, output_path, fmt):
    parser = PARSERS.get(fmt)
    if not parser:
        raise ValueError(f"Unsupported format: {fmt}. Supported: {list(PARSERS.keys())}")
    events = parser(log_path)
    if not events:
        print("  [WARN] No events found in log")
        return
    srt = events_to_srt(events)
    os.makedirs(os.path.dirname(output_path) or ".", exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as fh:
        fh.write(srt)
    print(f"  [OK] {len(events)} subtitles -> {os.path.basename(output_path)}")

"""CLI — drone-toolkit"""
import argparse
from .preprocess import run_preprocess
from .srt_from_log import generate_srt
from .stabilize import run_stabilize

def main():
    parser = argparse.ArgumentParser(prog="drone-toolkit", description="Drone footage batch processor v1.0")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("preprocess", help="Batch preprocess footage")
    p.add_argument("--input-dir", required=True)
    p.add_argument("--output-dir", required=True)
    p.add_argument("--mode", default="crop-9-16", choices=["crop-9-16","scale-fit","trim","noop"])
    p.add_argument("--quality", default="high", choices=["high","medium","preview"])
    s = sub.add_parser("stabilize", help="Stabilize video")
    s.add_argument("--input", required=True)
    s.add_argument("--output", required=True)
    r = sub.add_parser("srt", help="Generate SRT from flight log")
    r.add_argument("--log", required=True)
    r.add_argument("--output", required=True)
    r.add_argument("--format", default="dji", choices=["dji","ardupilot","px4"])
    args = parser.parse_args()
    if args.command == "preprocess":
        run_preprocess(args.input_dir, args.output_dir, args.mode, args.quality)
    elif args.command == "stabilize":
        run_stabilize(args.input, args.output)
    elif args.command == "srt":
        generate_srt(args.log, args.output, args.format)

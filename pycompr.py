#!/usr/bin/env python3

import argparse
import subprocess
from pathlib import Path

VIDEO_EXTS = {".mp4", ".mkv", ".mov", ".avi", ".webm"}

def compress_videos(input_folder: str, v_crf: int, a_q: int, output_folder: str):
    in_dir = Path(input_folder)
    out_dir = Path(output_folder) if output_folder else in_dir

    out_dir.mkdir(parents=True, exist_ok=True)

    for video in in_dir.iterdir():
        if not video.is_file() or video.suffix.lower() not in VIDEO_EXTS:
            continue

        output = out_dir / f"{video.stem}_compr{video.suffix}"

        if(Path.exists(output)):
            print(f"Skipping existing file {output}")
            continue

        cmd = [
            "ffmpeg",
            "-y",
            "-i", str(video),
            "-map_metadata", "0",
            "-c:v", "libx264",
            "-crf", str(v_crf),
            "-c:a", "aac",
            "-q:a", str(a_q),
            str(output)
        ]

        subprocess.run(cmd, check=True)

def main():
    parser = argparse.ArgumentParser(description="Batch compress videos with ffmpeg")
    parser.add_argument("input_folder", help="Folder containing video files")
    parser.add_argument( "-o", "--output-folder", default="./out", help="Output folder")
    parser.add_argument("--vcrf", type=int, default=28)
    parser.add_argument("--aq", type=int, default=4)

    args = parser.parse_args()
    compress_videos(args.input_folder, args.vcrf, args.aq, args.output_folder)

if __name__ == "__main__":
    main()

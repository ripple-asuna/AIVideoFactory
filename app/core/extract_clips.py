import argparse
import json
import os
import subprocess
import sqlite3

def insert_clip(
    filename,
    source_video,
    start,
    end,
    duration,
):
    conn = sqlite3.connect("/www/AIVideoFactory/data/database.db")

    cursor = conn.cursor()

    cursor.execute("""
    INSERT INTO clips (
        filename,
        source_video,
        start,
        end,
        duration
    )
    VALUES (?, ?, ?, ?, ?)
    """, (
        filename,
        source_video,
        start,
        end,
        duration
    ))

    conn.commit()
    conn.close()

def extract_clips(video_path, json_path, output_dir):
    with open(json_path, "r", encoding="utf-8") as f:
        data = json.load(f)

    os.makedirs(output_dir, exist_ok=True)

    for scene in data["scenes"]:
        clip_name = f"{scene['id']:06d}.mp4"
        output_path = os.path.join(output_dir, clip_name)

        start = scene["start"]
        duration = scene["duration"]

        print(f"导出 {clip_name}")

        cmd = [
            "ffmpeg",
            "-y",
            "-ss",
            str(start),
            "-i",
            video_path,
            "-t",
            str(duration),
            "-c:v",
            "libx264",
            "-c:a",
            "aac",
            output_path,
        ]

        subprocess.run(
            cmd,
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        insert_clip(
            clip_name,
            os.path.basename(video_path),
            start,
            start + duration,
            duration,
        )

    print("✅ 全部导出完成")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--video", required=True)
    parser.add_argument("--json", required=True)
    parser.add_argument("--output", required=True)

    args = parser.parse_args()

    extract_clips(
        args.video,
        args.json,
        args.output,
    )
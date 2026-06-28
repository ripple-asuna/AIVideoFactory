import argparse
import json
import os

from scenedetect import open_video, SceneManager
from scenedetect.detectors import ContentDetector


def detect_scenes(video_path, output_json, threshold=27.0):
    video = open_video(video_path)

    scene_manager = SceneManager()
    scene_manager.add_detector(ContentDetector(threshold=threshold))

    scene_manager.detect_scenes(video)

    scene_list = scene_manager.get_scene_list()

    result = {
        "video": os.path.basename(video_path),
        "scene_count": len(scene_list),
        "threshold": threshold,
        "scenes": []
    }

    for index, scene in enumerate(scene_list, start=1):
        start = scene[0].get_seconds()
        end = scene[1].get_seconds()

        result["scenes"].append({
            "id": index,
            "start": round(start, 3),
            "end": round(end, 3),
            "duration": round(end - start, 3)
        })

    os.makedirs(os.path.dirname(output_json), exist_ok=True)

    with open(output_json, "w", encoding="utf-8") as f:
        json.dump(result, f, indent=4, ensure_ascii=False)

    print(f"✅ 检测完成，共发现 {len(scene_list)} 个镜头")
    print(f"📄 JSON 已保存：{output_json}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()

    parser.add_argument("--input", required=True)
    parser.add_argument("--output", required=True)
    parser.add_argument("--threshold", type=float, default=27.0)

    args = parser.parse_args()

    detect_scenes(
        args.input,
        args.output,
        args.threshold
    )
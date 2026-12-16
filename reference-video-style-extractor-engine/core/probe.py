"""
Technical Video Probe Module
Extracts video and audio stream metadata, codecs, dimensions, framerate, and color properties using ffprobe.
"""
import subprocess
import json
import os
from typing import Dict, Any, Optional

def probe_video(video_path: str) -> Dict[str, Any]:
    """
    Probe video file using ffprobe and return clean technical dictionary.
    """
    if not os.path.exists(video_path):
        raise FileNotFoundError(f"Video file not found: {video_path}")

    cmd = [
        "ffprobe",
        "-v", "quiet",
        "-print_format", "json",
        "-show_format",
        "-show_streams",
        video_path
    ]

    result = subprocess.run(cmd, capture_output=True, text=True)
    if result.returncode != 0:
        raise RuntimeError(f"ffprobe failed on {video_path}: {result.stderr}")

    raw_data = json.loads(result.stdout)
    
    # Extract primary video stream
    v_stream = next((s for s in raw_data.get("streams", []) if s.get("codec_type") == "video"), {})
    # Extract primary audio stream
    a_stream = next((s for s in raw_data.get("streams", []) if s.get("codec_type") == "audio"), {})
    format_info = raw_data.get("format", {})

    width = int(v_stream.get("width", 0))
    height = int(v_stream.get("height", 0))

    # Rotation / Display Matrix
    rotation = 0
    if "tags" in v_stream and "rotate" in v_stream["tags"]:
        try:
            rotation = int(v_stream["tags"]["rotate"])
        except ValueError:
            rotation = 0
    for side_data in v_stream.get("side_data_list", []):
        if "rotation" in side_data:
            rotation = int(side_data["rotation"])

    # Calculate effective display dimensions
    if abs(rotation) in (90, 270):
        display_width, display_height = height, width
    else:
        display_width, display_height = width, height

    # Parse framerate (e.g., '30/1' -> 30.0)
    fps_str = v_stream.get("r_frame_rate", "30/1")
    try:
        if "/" in fps_str:
            num, den = fps_str.split("/")
            fps = float(num) / float(den) if float(den) != 0 else 30.0
        else:
            fps = float(fps_str)
    except:
        fps = 30.0

    duration = float(format_info.get("duration", v_stream.get("duration", 0.0)))
    aspect_ratio = f"{display_width}:{display_height}"
    orientation = "Vertical (9:16)" if display_height > display_width else "Landscape (16:9)" if display_width > display_height else "Square (1:1)"

    return {
        "file_path": os.path.abspath(video_path),
        "file_name": os.path.basename(video_path),
        "file_size_bytes": int(format_info.get("size", 0)),
        "file_size_mb": round(int(format_info.get("size", 0)) / (1024 * 1024), 2),
        "duration_sec": round(duration, 3),
        "total_frames": int(v_stream.get("nb_frames", round(duration * fps))),
        "width": width,
        "height": height,
        "display_width": display_width,
        "display_height": display_height,
        "orientation": orientation,
        "aspect_ratio": aspect_ratio,
        "fps": round(fps, 2),
        "rotation": rotation,
        "video_codec": v_stream.get("codec_name", "unknown"),
        "video_profile": v_stream.get("profile", "unknown"),
        "pixel_format": v_stream.get("pix_fmt", "unknown"),
        "color_space": v_stream.get("color_space", "bt709"),
        "color_primaries": v_stream.get("color_primaries", "bt709"),
        "color_transfer": v_stream.get("color_transfer", "bt709"),
        "bit_rate_kbps": round(int(format_info.get("bit_rate", v_stream.get("bit_rate", 0))) / 1000, 1),
        "audio_codec": a_stream.get("codec_name", "none"),
        "audio_sample_rate": int(a_stream.get("sample_rate", 0)),
        "audio_channels": int(a_stream.get("channels", 0)),
    }

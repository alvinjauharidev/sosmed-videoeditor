"""
Scene Detection & Cadence Extraction Module
Identifies scene cuts, shot durations, cadence rhythm, and generates contact sheets / keyframes.
"""
import subprocess
import os
import math
from typing import Dict, List, Any

def detect_scenes(video_path: str, threshold: float = 0.25, out_dir: str = "/tmp") -> Dict[str, Any]:
    """
    Detect scene cut timestamps and calculate cut cadence.
    """
    os.makedirs(out_dir, exist_ok=True)
    
    # Run ffprobe with scene filter to find cut timestamps
    # Using ffmpeg showinfo on select filter
    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-vf", f"select='gt(scene,{threshold})',showinfo",
        "-f", "null",
        "-"
    ]

    result = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    
    cut_timestamps: List[float] = []
    for line in result.stderr.splitlines():
        if "pts_time:" in line:
            parts = line.split("pts_time:")
            if len(parts) > 1:
                try:
                    t_val = float(parts[1].split()[0])
                    if not cut_timestamps or (t_val - cut_timestamps[-1] > 0.4): # debounce cuts < 0.4s
                        cut_timestamps.append(round(t_val, 3))
                except (ValueError, IndexError):
                    pass

    return {
        "threshold": threshold,
        "cuts_count": len(cut_timestamps),
        "cut_timestamps": cut_timestamps
    }

def generate_contact_sheet(
    video_path: str, 
    out_path: str, 
    fps_sample: float = 1.0, 
    columns: int = 4, 
    thumb_width: int = 270
) -> str:
    """
    Generate an overview visual contact sheet at a specified sampling rate.
    """
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    
    # Calculate duration first
    probe_cmd = ["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", video_path]
    dur_str = subprocess.check_output(probe_cmd, text=True).strip()
    duration = float(dur_str) if dur_str else 20.0

    total_samples = max(1, int(duration * fps_sample))
    rows = max(1, math.ceil(total_samples / columns))

    filter_str = f"fps={fps_sample},scale={thumb_width}:-1,tile={columns}x{rows}"
    cmd = [
        "ffmpeg", "-y",
        "-i", video_path,
        "-vf", filter_str,
        "-frames:v", "1",
        out_path
    ]

    subprocess.run(cmd, capture_output=True, check=True)
    return out_path

def extract_keyframes(video_path: str, timestamps: List[float], out_dir: str) -> List[str]:
    """
    Extract individual frame stills at key timestamps for color and typography analysis.
    """
    os.makedirs(out_dir, exist_ok=True)
    extracted = []

    for i, t in enumerate(timestamps):
        out_file = os.path.join(out_dir, f"keyframe_{i+1:02d}_{t:.2f}s.jpg")
        cmd = [
            "ffmpeg", "-y",
            "-ss", str(t),
            "-i", video_path,
            "-vframes", "1",
            "-q:v", "2",
            out_file
        ]
        res = subprocess.run(cmd, capture_output=True)
        if res.returncode == 0 and os.path.exists(out_file):
            extracted.append(out_file)

    return extracted

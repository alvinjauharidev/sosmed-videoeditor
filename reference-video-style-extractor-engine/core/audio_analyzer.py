"""
Audio & Loudness Analysis Module
Measures EBU R128 loudness metrics (Integrated LUFS, LRA, True Peak) and speech cadence.
"""
import subprocess
import os
import re
from typing import Dict, Any

def analyze_audio_loudness(video_path: str) -> Dict[str, Any]:
    """
    Run ffmpeg ebur128 filter to extract ITU-R BS.1770 / EBU R128 broadcast loudness parameters.
    """
    cmd = [
        "ffmpeg",
        "-i", video_path,
        "-filter:a", "ebur128=peak=true",
        "-f", "null",
        "-"
    ]

    res = subprocess.run(cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    stderr = res.stderr

    integrated_lufs = -16.0
    loudness_range = 3.0
    true_peak = -1.0

    # Parse ebur128 summary output
    m_i = re.search(r"Integrated loudness:\s+I:\s+([-\d.]+)\s+LUFS", stderr)
    if m_i:
        integrated_lufs = float(m_i.group(1))

    m_lra = re.search(r"Loudness range:\s+LRA:\s+([-\d.]+)\s+LU", stderr)
    if m_lra:
        loudness_range = float(m_lra.group(1))

    m_tp = re.search(r"True peak:\s+Peak:\s+([-\d.]+)\s+dBFS", stderr)
    if m_tp:
        true_peak = float(m_tp.group(1))

    # Silence / Pause detection
    silence_cmd = [
        "ffmpeg",
        "-i", video_path,
        "-af", "silencedetect=noise=-36dB:d=0.25",
        "-f", "null",
        "-"
    ]
    s_res = subprocess.run(silence_cmd, stderr=subprocess.PIPE, stdout=subprocess.DEVNULL, text=True)
    silences = re.findall(r"silence_duration:\s+([0-9.]+)", s_res.stderr)
    silence_count = len(silences)
    total_silence = sum(float(s) for s in silences) if silences else 0.0

    return {
        "integrated_lufs": integrated_lufs,
        "loudness_range_lra": loudness_range,
        "true_peak_dbfs": true_peak,
        "silence_count": silence_count,
        "total_silence_sec": round(total_silence, 2),
        "target_mastering_lufs": -16.0,
        "compliance": "Broadcast / Social Video Compliant" if abs(integrated_lufs - (-16.0)) <= 2.0 else "Needs Normalization"
    }

"""
AI Automation Engine Core Package
Modular forensic tools for reverse-engineering videos into deterministic design guidelines.
"""
from .probe import probe_video
from .scene_detector import detect_scenes, generate_contact_sheet, extract_keyframes
from .color_analyzer import analyze_palette, generate_palette_swatch
from .audio_analyzer import analyze_audio_loudness
from .guideline_builder import build_style_guideline

__all__ = [
    "probe_video",
    "detect_scenes",
    "generate_contact_sheet",
    "extract_keyframes",
    "analyze_palette",
    "generate_palette_swatch",
    "analyze_audio_loudness",
    "build_style_guideline",
]

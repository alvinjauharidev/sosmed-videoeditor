#!/usr/bin/env python3
"""
AI Automation Engine — Reference Video Style Extractor CLI
Dissects reference videos into deterministic visual, motion, color, and typographic guidelines.

Usage:
    python3 ai-automation-engine/extract_style.py --video path/to/video.mp4 --output STYLE_GUIDELINE.md
"""
import argparse
import sys
import os
import json
from pathlib import Path

# Add engine root to Python path
ENGINE_ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ENGINE_ROOT))

from core import (
    probe_video,
    detect_scenes,
    generate_contact_sheet,
    extract_keyframes,
    analyze_palette,
    generate_palette_swatch,
    analyze_audio_loudness,
    build_style_guideline,
)

def parse_args():
    parser = argparse.ArgumentParser(
        description="Extract forensic design, motion, and visual guidelines from a reference video.",
        formatter_class=argparse.ArgumentDefaultsHelpFormatter,
    )
    parser.add_argument(
        "-v", "--video",
        required=True,
        help="Path to the reference video file (MP4, MOV, WebM, etc.).",
    )
    parser.add_argument(
        "-o", "--output",
        default="STYLE_GUIDELINE.md",
        help="Output path for the generated markdown style guideline document.",
    )
    parser.add_argument(
        "-d", "--out-dir",
        default=None,
        help="Directory to save visual analysis artifacts (contact sheet, swatches, keyframes). Defaults to '<video_dir>/analysis/'.",
    )
    parser.add_argument(
        "--threshold",
        type=float,
        default=0.25,
        help="Scene cut sensitivity threshold (0.1 = sensitive, 0.4 = conservative).",
    )
    parser.add_argument(
        "--contact-fps",
        type=float,
        default=1.0,
        help="Sampling framerate for the visual overview contact sheet.",
    )
    parser.add_argument(
        "--title",
        default=None,
        help="Custom title for the style guideline document.",
    )
    parser.add_argument(
        "--json",
        action="store_true",
        help="Export raw technical data to an analysis.json file alongside the guideline.",
    )
    return parser.parse_args()

def main():
    args = parse_args()
    video_path = os.path.abspath(args.video)

    if not os.path.exists(video_path):
        print(f"❌ Error: Video file does not exist: {video_path}", file=sys.stderr)
        sys.exit(1)

    # Determine output artifacts directory
    if args.out_dir:
        out_dir = os.path.abspath(args.out_dir)
    else:
        video_dir = os.path.dirname(video_path)
        out_dir = os.path.join(video_dir, "analysis")
    
    frames_dir = os.path.join(out_dir, "frames")
    os.makedirs(frames_dir, exist_ok=True)

    video_name = os.path.basename(video_path)
    title = args.title or f"Style & Motion Guideline — {video_name}"

    print("=" * 60)
    print("🚀 AI AUTOMATION ENGINE — VIDEO STYLE EXTRACTOR")
    print(f"   Target: {video_path}")
    print(f"   Artifacts: {out_dir}")
    print("=" * 60)

    # 1. Technical Probe
    print("\n[1/5] 🔍 Probing video & audio stream metadata...")
    probe_data = probe_video(video_path)
    print(f"      Resolution : {probe_data['display_width']}x{probe_data['display_height']} ({probe_data['orientation']})")
    print(f"      Framerate  : {probe_data['fps']} fps | Duration: {probe_data['duration_sec']}s")
    print(f"      Codec      : {probe_data['video_codec']} ({probe_data['pixel_format']}) | Bitrate: {probe_data['bit_rate_kbps']} kbps")

    # 2. Scene Detection & Cadence
    print("\n[2/5] 🎬 Detecting scene cuts and shot cadence...")
    scene_data = detect_scenes(video_path, threshold=args.threshold, out_dir=out_dir)
    cuts = scene_data["cut_timestamps"]
    print(f"      Detected {len(cuts)} cuts (threshold={args.threshold})")
    if cuts:
        print(f"      Cut timestamps: {', '.join(f'{t}s' for t in cuts[:8])}{'...' if len(cuts) > 8 else ''}")

    # Generate visual contact sheet
    contact_sheet_path = os.path.join(out_dir, "contact_sheet.jpg")
    print("      Generating 1fps contact sheet...")
    generate_contact_sheet(video_path, contact_sheet_path, fps_sample=args.contact_fps)
    print(f"      ✓ Contact sheet saved: {contact_sheet_path}")

    # Extract keyframes for color and layout analysis
    sample_timestamps = [0.5] + cuts[:8] + [max(0.5, probe_data["duration_sec"] - 0.5)]
    # De-duplicate timestamps
    sample_timestamps = sorted(list(set(round(t, 2) for t in sample_timestamps)))
    print(f"      Extracting {len(sample_timestamps)} sample keyframes...")
    keyframe_paths = extract_keyframes(video_path, sample_timestamps, frames_dir)
    print(f"      ✓ Extracted {len(keyframe_paths)} keyframes to {frames_dir}")

    # 3. Color & Visual Palette Analysis
    print("\n[3/5] 🎨 Analyzing dominant color system & design tokens...")
    color_data = analyze_palette(keyframe_paths)
    tokens = color_data.get("tokens", [])
    print(f"      Extracted {len(tokens)} core design tokens:")
    for t in tokens:
        print(f"        • {t['role']:<32}: {t['hex']} ({t['rgb']})")

    swatch_path = os.path.join(out_dir, "color_palette_swatch.png")
    generate_palette_swatch(tokens, swatch_path)
    print(f"      ✓ Color swatch card saved: {swatch_path}")

    # 4. Audio & Loudness Analysis
    print("\n[4/5] 🔊 Measuring audio dynamics & EBU R128 loudness...")
    audio_data = analyze_audio_loudness(video_path)
    print(f"      Integrated Loudness : {audio_data['integrated_lufs']} LUFS (Target: -16.0 LUFS)")
    print(f"      Loudness Range (LRA): {audio_data['loudness_range_lra']} LU")
    print(f"      True Peak Ceiling   : {audio_data['true_peak_dbfs']} dBFS")
    print(f"      Silence Pauses      : {audio_data['silence_count']} events ({audio_data['total_silence_sec']}s total)")

    # 5. Synthesize STYLE_GUIDELINE.md
    print("\n[5/5] 📝 Synthesizing production-ready STYLE_GUIDELINE.md...")
    guideline_md = build_style_guideline(
        probe_data=probe_data,
        scene_data=scene_data,
        color_data=color_data,
        audio_data=audio_data,
        title=title,
    )

    output_path = os.path.abspath(args.output)
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(guideline_md)

    print(f"      ✓ Style guideline successfully written to: {output_path}")

    if args.json:
        json_report = {
            "probe": probe_data,
            "scene": scene_data,
            "color": color_data,
            "audio": audio_data,
        }
        json_path = os.path.join(out_dir, "analysis_report.json")
        with open(json_path, "w", encoding="utf-8") as f:
            json.dump(json_report, f, indent=2)
        print(f"      ✓ Technical JSON report saved: {json_path}")

    print("\n" + "=" * 60)
    print("✨ EXTRACTION COMPLETED SUCCESSFULLY!")
    print(f"📄 Guideline Document : {output_path}")
    print(f"🖼️  Contact Sheet      : {contact_sheet_path}")
    print(f"🎨 Palette Swatch     : {swatch_path}")
    print(f"📁 Keyframe Stills    : {frames_dir}")
    print("=" * 60)

if __name__ == "__main__":
    main()

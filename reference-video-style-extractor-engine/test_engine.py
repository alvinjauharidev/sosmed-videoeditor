#!/usr/bin/env python3
"""
Unit and Integration Test for AI Automation Engine.
Validates metadata probing, scene cuts, palette extraction, audio analysis, and guideline building.
"""
import os
import sys
import tempfile
import unittest
from pathlib import Path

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

SAMPLE_VIDEO = "/home/alvinjauhari/Desktop/AI-AGENT/motion-editing/assets/video-reference/REFERENCE VIDEO.mp4"

class TestAIAutomationEngine(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        if not os.path.exists(SAMPLE_VIDEO):
            raise unittest.SkipTest(f"Reference video not found: {SAMPLE_VIDEO}")
        cls.temp_dir = tempfile.mkdtemp(prefix="ai_engine_test_")

    def test_01_probe_video(self):
        info = probe_video(SAMPLE_VIDEO)
        self.assertIn("width", info)
        self.assertIn("height", info)
        self.assertIn("fps", info)
        self.assertGreater(info["duration_sec"], 0)
        self.assertEqual(info["display_width"], 720)
        self.assertEqual(info["display_height"], 1280)

    def test_02_detect_scenes(self):
        scenes = detect_scenes(SAMPLE_VIDEO, threshold=0.25, out_dir=self.temp_dir)
        self.assertIn("cuts_count", scenes)
        self.assertIn("cut_timestamps", scenes)
        self.assertIsInstance(scenes["cut_timestamps"], list)

    def test_03_contact_sheet(self):
        sheet_path = os.path.join(self.temp_dir, "test_contact_sheet.jpg")
        out = generate_contact_sheet(SAMPLE_VIDEO, sheet_path, fps_sample=0.5, columns=3)
        self.assertTrue(os.path.exists(out))
        self.assertGreater(os.path.getsize(out), 1000)

    def test_04_extract_keyframes_and_palette(self):
        kf_dir = os.path.join(self.temp_dir, "keyframes")
        kfs = extract_keyframes(SAMPLE_VIDEO, [1.0, 5.0, 10.0], kf_dir)
        self.assertGreater(len(kfs), 0)

        palette = analyze_palette(kfs)
        self.assertIn("tokens", palette)
        self.assertGreaterEqual(len(palette["tokens"]), 4)

        swatch_path = os.path.join(self.temp_dir, "test_swatch.png")
        generate_palette_swatch(palette["tokens"], swatch_path)
        self.assertTrue(os.path.exists(swatch_path))

    def test_05_audio_analysis(self):
        audio_info = analyze_audio_loudness(SAMPLE_VIDEO)
        self.assertIn("integrated_lufs", audio_info)
        self.assertIn("loudness_range_lra", audio_info)
        self.assertIn("true_peak_dbfs", audio_info)
        self.assertLess(audio_info["integrated_lufs"], 0)

    def test_06_build_guideline(self):
        probe_info = probe_video(SAMPLE_VIDEO)
        scene_info = detect_scenes(SAMPLE_VIDEO, threshold=0.25, out_dir=self.temp_dir)
        kf_dir = os.path.join(self.temp_dir, "keyframes")
        kfs = extract_keyframes(SAMPLE_VIDEO, [1.0, 5.0], kf_dir)
        palette_info = analyze_palette(kfs)
        audio_info = analyze_audio_loudness(SAMPLE_VIDEO)

        guideline = build_style_guideline(
            probe_data=probe_info,
            scene_data=scene_info,
            color_data=palette_info,
            audio_data=audio_info,
            title="Test Automated Style Guideline"
        )
        self.assertIn("# Test Automated Style Guideline", guideline)
        self.assertIn("## 1. Executive Forensic Summary", guideline)
        self.assertIn("## 2. Color System & Design Tokens", guideline)
        self.assertIn("## 5. Motion Doctrine, Easing & Physics", guideline)

if __name__ == "__main__":
    unittest.main()

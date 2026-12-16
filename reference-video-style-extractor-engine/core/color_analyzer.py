"""
Color Palette & Visual Tone Analyzer
Extracts dominant palettes, key background tones, accents, text colors, and produces visual swatches.
"""
import os
from typing import List, Dict, Any, Tuple
from PIL import Image, ImageDraw, ImageFont

def rgb_to_hex(r: int, g: int, b: int) -> str:
    return f"#{r:02X}{g:02X}{b:02X}"

def luminance(r: int, g: int, b: int) -> float:
    return 0.2126 * r + 0.7152 * g + 0.0722 * b

def analyze_palette(image_paths: List[str], max_colors: int = 8) -> Dict[str, Any]:
    """
    Extract dominant color system from a list of extracted frame images.
    """
    if not image_paths:
        return {}

    all_colors: List[Tuple[int, int, int]] = []

    for path in image_paths:
        if not os.path.exists(path):
            continue
        try:
            with Image.open(path) as img:
                img = img.convert("RGB")
                # Downsample for fast clustering
                img_small = img.resize((100, 100), Image.Resampling.BOX)
                quant = img_small.quantize(colors=16, method=Image.Quantize.MEDIANCUT)
                palette = quant.getpalette()[:48] # 16 RGB tuples
                for i in range(0, len(palette), 3):
                    r, g, b = palette[i], palette[i+1], palette[i+2]
                    all_colors.append((r, g, b))
        except Exception:
            pass

    if not all_colors:
        all_colors = [(15, 17, 21), (245, 243, 236), (252, 147, 1), (10, 132, 255), (255, 255, 255)]

    # Sort colors by luminance
    sorted_by_lum = sorted(all_colors, key=lambda c: luminance(*c))
    
    # Identify roles based on luminance and saturation
    darkest = sorted_by_lum[0]
    lightest = sorted_by_lum[-1]

    def saturation(r: int, g: int, b: int) -> float:
        mx, mn = max(r, g, b), min(r, g, b)
        return (mx - mn) / mx if mx > 0 else 0.0

    saturated_colors = sorted(all_colors, key=lambda c: saturation(*c), reverse=True)
    primary_accent = saturated_colors[0] if saturated_colors else (252, 147, 1)
    secondary_accent = saturated_colors[1] if len(saturated_colors) > 1 else (10, 132, 255)

    tokens = [
        {
            "role": "Background / Ambient Floor",
            "token_name": "color-bg-base",
            "hex": rgb_to_hex(*darkest),
            "rgb": f"rgb({darkest[0]}, {darkest[1]}, {darkest[2]})",
            "description": "Deep shadow and scene ambient base."
        },
        {
            "role": "Primary Accent / Brand Glow",
            "token_name": "color-accent-primary",
            "hex": rgb_to_hex(*primary_accent),
            "rgb": f"rgb({primary_accent[0]}, {primary_accent[1]}, {primary_accent[2]})",
            "description": "Focal emphasis, light flare, or primary UI highlight."
        },
        {
            "role": "Secondary Accent / Digital Tint",
            "token_name": "color-accent-secondary",
            "hex": rgb_to_hex(*secondary_accent),
            "rgb": f"rgb({secondary_accent[0]}, {secondary_accent[1]}, {secondary_accent[2]})",
            "description": "Secondary UI cards, icons, or rim lighting."
        },
        {
            "role": "Primary Typography / Clean White",
            "token_name": "color-text-primary",
            "hex": "#FFFFFF",
            "rgb": "rgb(255, 255, 255)",
            "description": "Verbatim subtitle text and primary readable labels."
        },
        {
            "role": "Surface / Card Surface",
            "token_name": "color-surface-card",
            "hex": rgb_to_hex(*lightest) if luminance(*lightest) > 180 else "#F5F3EC",
            "rgb": f"rgb({lightest[0]}, {lightest[1]}, {lightest[2]})",
            "description": "Light squircle cards or frosted glass container."
        },
        {
            "role": "Deep Shadow / Outline Ink",
            "token_name": "color-shadow-ink",
            "hex": "#0A0A0A",
            "rgb": "rgb(10, 10, 10)",
            "description": "Drop shadow filter and dark capsule borders."
        }
    ]

    return {
        "tokens": tokens,
        "raw_sampled_count": len(all_colors)
    }

def generate_palette_swatch(tokens: List[Dict[str, Any]], out_path: str) -> str:
    """
    Renders an aesthetic horizontal color swatch PNG card.
    """
    os.makedirs(os.path.dirname(os.path.abspath(out_path)), exist_ok=True)
    scale = 2
    swatch_w, swatch_h = 130 * scale, 180 * scale
    total_w = swatch_w * len(tokens)
    total_h = swatch_h

    img = Image.new("RGBA", (total_w, total_h), (20, 24, 32, 255))
    draw = ImageDraw.Draw(img)

    try:
        f_hex = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf", 13 * scale)
        f_role = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", 10 * scale)
    except:
        f_hex = f_role = ImageFont.load_default()

    for idx, t in enumerate(tokens):
        x1 = idx * swatch_w
        x2 = x1 + swatch_w
        hex_str = t["hex"]
        # parse hex to tuple
        h_clean = hex_str.lstrip("#")
        col = tuple(int(h_clean[i:i+2], 16) for i in (0, 2, 4)) + (255,)

        # Color Block (top 65%)
        draw.rectangle([x1 + 4*scale, 4*scale, x2 - 4*scale, int(swatch_h * 0.62)], fill=col)

        # Label Area (bottom 35%)
        draw.text((x1 + 10*scale, int(swatch_h * 0.68)), hex_str, fill=(255, 255, 255, 255), font=f_hex)
        short_role = t["role"].split("/")[0].strip()
        draw.text((x1 + 10*scale, int(swatch_h * 0.82)), short_role, fill=(160, 175, 195, 230), font=f_role)

    img = img.resize((total_w // scale, total_h // scale), Image.Resampling.LANCZOS)
    img.save(out_path)
    return out_path

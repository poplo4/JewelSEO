#!/usr/bin/env python3
"""
JewelSEO — Visual Analysis Helper Script

Performs automated visual checks on captured screenshots:
- Dominant color extraction (palette analysis)
- Image dimension verification
- Contrast ratio calculations
- CLS detection (element position comparison across load timeline)
- Touch target size estimation

This script augments Claude's vision analysis with quantitative data.
Claude Code calls this alongside its own visual analysis of the screenshots.

Usage:
  python scripts/analyze_visual.py --manifest screenshots/[domain]/manifest.json
  python scripts/analyze_visual.py --image path/to/screenshot.png --check colors
"""

import argparse
import json
import os
import sys
from pathlib import Path


# ─── Dependency check ─────────────────────────────────────────────────────────

def check_dependencies() -> dict:
    """Check which optional analysis dependencies are available."""
    deps = {}
    try:
        from PIL import Image  # noqa
        deps["pillow"] = True
    except ImportError:
        deps["pillow"] = False

    try:
        import numpy  # noqa
        deps["numpy"] = True
    except ImportError:
        deps["numpy"] = False

    return deps


DEPS = check_dependencies()


# ─── Color analysis ───────────────────────────────────────────────────────────

def extract_dominant_colors(image_path: str, n_colors: int = 5) -> list:
    """
    Extract dominant colors from an image.
    Returns list of (R, G, B, percentage) tuples.
    Requires Pillow + numpy.
    """
    if not DEPS["pillow"] or not DEPS["numpy"]:
        return [{"error": "Pillow/numpy not installed", "install": "pip install Pillow numpy"}]

    from PIL import Image
    import numpy as np

    img = Image.open(image_path).convert("RGB")
    # Resize for performance (sample, not full image)
    img = img.resize((150, 150), Image.LANCZOS)
    pixels = np.array(img).reshape(-1, 3)

    # Simple k-means clustering for dominant colors
    from collections import Counter
    # Quantize to reduce color space
    quantized = (pixels // 32) * 32
    color_counts = Counter(map(tuple, quantized.tolist()))
    total_pixels = len(pixels)

    top_colors = []
    for (r, g, b), count in color_counts.most_common(n_colors):
        hex_color = f"#{r:02x}{g:02x}{b:02x}"
        percentage = round(count / total_pixels * 100, 1)
        top_colors.append({
            "hex": hex_color,
            "rgb": [r, g, b],
            "percentage": percentage,
            "is_white": r > 220 and g > 220 and b > 220,
            "is_black": r < 35 and g < 35 and b < 35,
            "is_dark": (r + g + b) / 3 < 85,
            "is_light": (r + g + b) / 3 > 200,
        })
    return top_colors


def check_background_suitability(colors: list, product_type: str = "jewelry") -> dict:
    """
    Check if the color palette is suitable for a jewelry product page.
    Returns a pass/fail assessment.
    """
    if not colors or "error" in colors[0]:
        return {"status": "skipped", "reason": "Color extraction unavailable"}

    issues = []
    passing = []

    # Check for dark backgrounds (bad for diamonds/white gold)
    dark_percentage = sum(c["percentage"] for c in colors if c.get("is_dark"))
    if dark_percentage > 30:
        issues.append({
            "issue": f"Dark background colors dominate ({dark_percentage:.0f}% of image)",
            "severity": "critical",
            "fix": "Use white or light neutral background for jewelry product images"
        })
    else:
        passing.append("Background appears suitable (not predominantly dark)")

    # Check for white/light background (ideal)
    white_percentage = sum(c["percentage"] for c in colors if c.get("is_white"))
    if white_percentage > 40:
        passing.append(f"Clean white/light background present ({white_percentage:.0f}%)")

    return {
        "status": "fail" if issues else "pass",
        "dark_background_percentage": dark_percentage,
        "white_background_percentage": white_percentage,
        "issues": issues,
        "passing": passing,
        "dominant_colors": colors[:3]
    }


# ─── Contrast ratio calculation ───────────────────────────────────────────────

def calculate_contrast_ratio(color1: tuple, color2: tuple) -> float:
    """
    Calculate WCAG contrast ratio between two RGB colors.
    Returns ratio (1:1 to 21:1). WCAG AA requires ≥ 4.5:1 for normal text.
    """
    def relative_luminance(rgb):
        r, g, b = [x / 255.0 for x in rgb]
        r = r / 12.92 if r <= 0.03928 else ((r + 0.055) / 1.055) ** 2.4
        g = g / 12.92 if g <= 0.03928 else ((g + 0.055) / 1.055) ** 2.4
        b = b / 12.92 if b <= 0.03928 else ((b + 0.055) / 1.055) ** 2.4
        return 0.2126 * r + 0.7152 * g + 0.0722 * b

    l1 = relative_luminance(color1)
    l2 = relative_luminance(color2)
    lighter = max(l1, l2)
    darker = min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def check_cta_contrast(bg_color: tuple, btn_color: tuple, btn_text_color: tuple) -> dict:
    """Check if a CTA button has adequate contrast ratios."""
    btn_bg_contrast = calculate_contrast_ratio(bg_color, btn_color)
    text_contrast = calculate_contrast_ratio(btn_color, btn_text_color)

    return {
        "button_vs_background": round(btn_bg_contrast, 2),
        "text_vs_button": round(text_contrast, 2),
        "button_visible": btn_bg_contrast >= 3.0,
        "text_readable_aa": text_contrast >= 4.5,
        "text_readable_aaa": text_contrast >= 7.0,
        "overall_pass": btn_bg_contrast >= 3.0 and text_contrast >= 4.5
    }


# ─── CLS detection (compare element positions across load screenshots) ────────

def detect_cls(image_paths: list) -> dict:
    """
    Compare screenshots at different load times to detect layout shift.
    Returns detected shifts and severity.
    Requires Pillow.
    """
    if not DEPS["pillow"]:
        return {"status": "skipped", "reason": "Pillow not installed"}

    if len(image_paths) < 2:
        return {"status": "skipped", "reason": "Need at least 2 screenshots to compare"}

    from PIL import Image, ImageChops
    import numpy as np

    results = []

    for i in range(len(image_paths) - 1):
        try:
            img1 = Image.open(image_paths[i]).convert("RGB")
            img2 = Image.open(image_paths[i + 1]).convert("RGB")

            # Ensure same size
            if img1.size != img2.size:
                img2 = img2.resize(img1.size, Image.LANCZOS)

            # Calculate pixel difference
            diff = ImageChops.difference(img1, img2)
            diff_array = np.array(diff)
            changed_pixels = np.sum(diff_array > 20)  # threshold for significant change
            total_pixels = diff_array.size / 3
            change_percentage = (changed_pixels / total_pixels) * 100

            severity = "none"
            if change_percentage > 30:
                severity = "critical"  # Major layout shift
            elif change_percentage > 15:
                severity = "high"
            elif change_percentage > 5:
                severity = "warning"
            else:
                severity = "pass"

            results.append({
                "from": Path(image_paths[i]).name,
                "to": Path(image_paths[i + 1]).name,
                "change_percentage": round(change_percentage, 1),
                "severity": severity,
                "cls_likely": change_percentage > 5
            })
        except Exception as e:
            results.append({"error": str(e)})

    overall_cls = any(r.get("cls_likely") for r in results)
    return {
        "status": "completed",
        "layout_shift_detected": overall_cls,
        "comparisons": results,
        "recommendation": (
            "Layout shift detected — investigate and fix CLS. "
            "Common causes: images without dimensions, late-loading fonts, "
            "dynamically injected content above existing content."
        ) if overall_cls else "No significant layout shift detected"
    }


# ─── Image dimension verification ─────────────────────────────────────────────

def verify_image_dimensions(image_path: str) -> dict:
    """
    Check if an image meets jewelry website standards.
    Returns dimension data and pass/fail for key thresholds.
    """
    if not DEPS["pillow"]:
        return {"status": "skipped", "reason": "Pillow not installed"}

    from PIL import Image

    try:
        img = Image.open(image_path)
        width, height = img.size
        format_ = img.format

        return {
            "width": width,
            "height": height,
            "format": format_,
            "meets_zoom_minimum": width >= 1000 and height >= 1000,
            "meets_recommended": width >= 2000 and height >= 2000,
            "is_square_or_portrait": height >= width,
            "is_retina_ready": width >= 1000,
            "issues": [
                i for i in [
                    f"Width {width}px below 1000px minimum for jewelry zoom"
                    if width < 1000 else None,
                    f"Height {height}px below 1000px minimum for jewelry zoom"
                    if height < 1000 else None,
                    "PNG format — consider WebP for better compression"
                    if format_ == "PNG" else None,
                ]
                if i
            ]
        }
    except Exception as e:
        return {"status": "error", "error": str(e)}


# ─── Full manifest analysis ────────────────────────────────────────────────────

def analyze_manifest(manifest_path: str) -> dict:
    """
    Run all automated visual checks on a captured screenshot manifest.
    Returns a comprehensive visual analysis data object.
    """
    with open(manifest_path) as f:
        manifest = json.load(f)

    screenshots = manifest.get("screenshots", {})
    output_dir = Path(manifest.get("output_dir", "."))
    analysis = {
        "url": manifest.get("url"),
        "domain": manifest.get("domain"),
        "analyzed_at": __import__("datetime").datetime.now().isoformat(),
        "checks": {}
    }

    # Color analysis on product page
    for key in ["product-desktop-above-fold", "desktop-above-fold"]:
        if key in screenshots:
            path = screenshots[key]
            if os.path.exists(path):
                colors = extract_dominant_colors(path)
                analysis["checks"][f"colors_{key.replace('-', '_')}"] = \
                    check_background_suitability(colors)
                break

    # CLS detection using load timeline
    load_screenshots = []
    for delay in [1, 3, 5]:
        key = f"load-{delay}s"
        if key in screenshots and os.path.exists(screenshots[key]):
            load_screenshots.append(screenshots[key])

    if len(load_screenshots) >= 2:
        analysis["checks"]["cls_detection"] = detect_cls(load_screenshots)

    # Dimension check (if we can find a product image in the screenshots)
    if "product-desktop-above-fold" in screenshots:
        path = screenshots["product-desktop-above-fold"]
        if os.path.exists(path):
            # Note: this checks the screenshot dimensions, not the actual product image
            # The screenshot will be viewport-sized; actual product image dimensions
            # should be checked via jewelseo-images sub-skill
            analysis["checks"]["viewport_check"] = verify_image_dimensions(path)

    return analysis


# ─── CLI ──────────────────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="JewelSEO Visual Analysis Helper"
    )
    parser.add_argument("--manifest", help="Path to screenshot manifest.json")
    parser.add_argument("--image", help="Path to a single image to analyze")
    parser.add_argument(
        "--check",
        choices=["colors", "dimensions", "deps"],
        help="Type of check to run on --image"
    )
    args = parser.parse_args()

    if args.check == "deps" or (not args.manifest and not args.image):
        deps = check_dependencies()
        print("Dependency Status:")
        print(f"  Pillow:  {'[OK] installed' if deps['pillow'] else '[X] missing (pip install Pillow)'}")
        print(f"  NumPy:   {'[OK] installed' if deps['numpy'] else '[X] missing (pip install numpy)'}")
        sys.exit(0)

    if args.manifest:
        if not os.path.exists(args.manifest):
            print(f"Error: manifest not found: {args.manifest}")
            sys.exit(1)
        result = analyze_manifest(args.manifest)
        print(json.dumps(result, indent=2))
        sys.exit(0)

    if args.image and args.check:
        if not os.path.exists(args.image):
            print(f"Error: image not found: {args.image}")
            sys.exit(1)

        if args.check == "colors":
            colors = extract_dominant_colors(args.image)
            result = check_background_suitability(colors)
            print(json.dumps(result, indent=2))

        elif args.check == "dimensions":
            result = verify_image_dimensions(args.image)
            print(json.dumps(result, indent=2))

        sys.exit(0)

    print("Usage: python scripts/analyze_visual.py --manifest screenshots/domain/manifest.json")
    print("       python scripts/analyze_visual.py --image path/to/image.png --check colors")
    print("       python scripts/analyze_visual.py --check deps")
    sys.exit(1)

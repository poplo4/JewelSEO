#!/usr/bin/env python3
"""
JewelSEO — Screenshot Capture Script
Powered by Playwright

Usage:
  python scripts/capture_screenshots.py --url https://yourstore.com
  python scripts/capture_screenshots.py --url https://yourstore.com --product https://yourstore.com/products/ring
  python scripts/capture_screenshots.py --check   (verify Playwright is installed)

Output: screenshots/[domain]/ folder with all captures
"""

import argparse
import json
import os
import re
import sys
import time
from datetime import datetime
from pathlib import Path
from urllib.parse import urlparse


# ─── Playwright availability check ────────────────────────────────────────────

def check_playwright():
    try:
        from playwright.sync_api import sync_playwright  # noqa: F401
        print("Playwright OK")
        return True
    except ImportError:
        print("Playwright NOT installed")
        print("Install with: pip install playwright && playwright install chromium")
        return False


# ─── Config ───────────────────────────────────────────────────────────────────

VIEWPORTS = [
    {"name": "desktop",      "width": 1920, "height": 1080},
    {"name": "laptop",       "width": 1366, "height": 768},
    {"name": "tablet",       "width": 768,  "height": 1024},
    {"name": "mobile",       "width": 375,  "height": 812},
    {"name": "mobile-small", "width": 320,  "height": 568},
]

USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) "
    "Chrome/121.0.0.0 Safari/537.36"
)

POPUP_SELECTORS = [
    # Cookie banners
    "[id*='cookie']", "[class*='cookie']", "[id*='consent']", "[class*='consent']",
    "[id*='gdpr']", "[class*='gdpr']", "[id*='CookieConsent']",
    # Newsletter popups
    "[class*='popup']", "[class*='modal']", "[class*='overlay']",
    "[id*='popup']", "[id*='modal']", "[id*='newsletter']",
    # Common close button patterns
    "[aria-label*='close']", "[aria-label*='Close']", "[class*='close']",
    "button[class*='dismiss']", "button[class*='decline']",
]

DISMISS_BUTTON_TEXT = [
    "close", "dismiss", "decline", "no thanks", "no, thanks",
    "accept", "accept all", "got it", "i understand", "continue",
    "×", "✕", "x",
]


# ─── Helpers ──────────────────────────────────────────────────────────────────

def sanitize_domain(url: str) -> str:
    """Extract clean domain name for folder naming."""
    parsed = urlparse(url)
    domain = parsed.netloc.replace("www.", "")
    return re.sub(r"[^a-zA-Z0-9\-\.]", "_", domain)


def get_output_dir(url: str) -> Path:
    """Create and return the screenshots output directory."""
    domain = sanitize_domain(url)
    output_dir = Path("screenshots") / domain
    output_dir.mkdir(parents=True, exist_ok=True)
    return output_dir


def find_product_url(page, base_url: str) -> str | None:
    """Try to find a product page URL from the homepage."""
    # Shopify pattern
    links = page.query_selector_all("a[href*='/products/']")
    if links:
        href = links[0].get_attribute("href")
        if href:
            return href if href.startswith("http") else base_url.rstrip("/") + href

    # WooCommerce pattern
    links = page.query_selector_all("a[href*='/product/']")
    if links:
        href = links[0].get_attribute("href")
        if href:
            return href if href.startswith("http") else base_url.rstrip("/") + href

    # Generic: look for links containing jewelry keywords
    for keyword in ["ring", "necklace", "bracelet", "earring", "pendant", "diamond"]:
        links = page.query_selector_all(f"a[href*='{keyword}']")
        for link in links[:3]:
            href = link.get_attribute("href")
            if href and not any(x in href for x in ["#", "javascript:", "mailto:"]):
                return href if href.startswith("http") else base_url.rstrip("/") + href

    return None


def find_collection_url(page, base_url: str) -> str | None:
    """Try to find a collection/category page URL."""
    # Shopify
    links = page.query_selector_all("a[href*='/collections/']")
    if links:
        href = links[0].get_attribute("href")
        if href and "all" not in href.lower():
            return href if href.startswith("http") else base_url.rstrip("/") + href

    # WooCommerce
    links = page.query_selector_all("a[href*='/product-category/']")
    if links:
        href = links[0].get_attribute("href")
        if href:
            return href if href.startswith("http") else base_url.rstrip("/") + href

    return None


def dismiss_overlays(page):
    """Attempt to close cookie banners and popups."""
    for selector in POPUP_SELECTORS:
        try:
            elements = page.query_selector_all(selector)
            for el in elements[:3]:
                if el.is_visible():
                    # Try to find a close button within this element
                    close_btn = el.query_selector(
                        "button, [role='button'], a[class*='close'], "
                        "span[class*='close'], [aria-label*='close']"
                    )
                    if close_btn and close_btn.is_visible():
                        close_btn.click()
                        time.sleep(0.3)
        except Exception:
            pass

    # Also try clicking any visible buttons with dismiss text
    try:
        buttons = page.query_selector_all("button")
        for btn in buttons[:10]:
            try:
                text = (btn.inner_text() or "").strip().lower()
                if any(d in text for d in DISMISS_BUTTON_TEXT) and btn.is_visible():
                    btn.click()
                    time.sleep(0.3)
            except Exception:
                pass
    except Exception:
        pass


# ─── Core screenshot function ─────────────────────────────────────────────────

def take_screenshot(page, output_dir: Path, name: str, full_page: bool = False) -> str:
    """Take a screenshot and save to file. Returns the file path."""
    filepath = output_dir / f"{name}.png"
    try:
        page.screenshot(path=str(filepath), full_page=full_page)
        return str(filepath)
    except Exception as e:
        print(f"  ⚠ Screenshot failed for {name}: {e}")
        return None


def capture_load_timeline(context, url: str, output_dir: Path, viewport: dict) -> list:
    """Capture screenshots at 1s, 3s, 5s after navigation."""
    captured = []
    for delay in [1, 3, 5]:
        try:
            page = context.new_page()
            page.set_viewport_size({"width": viewport["width"], "height": viewport["height"]})
            page.goto(url, wait_until="commit")  # Don't wait for full load
            time.sleep(delay)
            path = take_screenshot(page, output_dir, f"load-{delay}s")
            if path:
                captured.append(path)
            page.close()
        except Exception as e:
            print(f"  ⚠ Load timeline {delay}s failed: {e}")
    return captured


# ─── Main capture function ────────────────────────────────────────────────────

def capture_all_screenshots(url: str, product_url: str = None) -> dict:
    """
    Main function: capture all screenshots for a jewelry site.
    Returns a dict with all captured screenshot paths and metadata.
    """
    from playwright.sync_api import sync_playwright

    output_dir = get_output_dir(url)
    results = {
        "url": url,
        "domain": sanitize_domain(url),
        "output_dir": str(output_dir),
        "captured_at": datetime.now().isoformat(),
        "screenshots": {},
        "pages": {},
        "errors": []
    }

    print(f"\n💎 JewelSEO Visual Capture")
    print(f"   URL: {url}")
    print(f"   Output: {output_dir}/")
    print(f"   Date: {results['captured_at'][:10]}\n")

    with sync_playwright() as p:
        browser = p.chromium.launch(headless=True)

        # ── Desktop viewport (primary) ──────────────────────────────────────
        desktop_vp = VIEWPORTS[0]  # 1920×1080
        context = browser.new_context(
            viewport={"width": desktop_vp["width"], "height": desktop_vp["height"]},
            user_agent=USER_AGENT,
            locale="en-CA",
            timezone_id="America/Edmonton",
        )
        page = context.new_page()

        # ── Homepage captures ───────────────────────────────────────────────
        print("📸 Homepage (desktop)...")
        try:
            page.goto(url, wait_until="networkidle", timeout=30000)
            page.wait_for_timeout(2000)  # Extra wait for lazy images

            # Above-fold
            path = take_screenshot(page, output_dir, "desktop-above-fold")
            if path:
                results["screenshots"]["desktop-above-fold"] = path
                print(f"   ✓ desktop-above-fold.png")

            # Full page
            path = take_screenshot(page, output_dir, "desktop-full-page", full_page=True)
            if path:
                results["screenshots"]["desktop-full-page"] = path
                print(f"   ✓ desktop-full-page.png")

            # With popups — wait extra time for popup triggers
            page.wait_for_timeout(4000)
            path = take_screenshot(page, output_dir, "with-popups")
            if path:
                results["screenshots"]["with-popups"] = path
                print(f"   ✓ with-popups.png")

            # Clean state — dismiss overlays
            dismiss_overlays(page)
            page.wait_for_timeout(500)
            path = take_screenshot(page, output_dir, "clean-state")
            if path:
                results["screenshots"]["clean-state"] = path
                print(f"   ✓ clean-state.png")

            # Find product and collection URLs while on homepage
            if not product_url:
                product_url = find_product_url(page, url)
                if product_url:
                    print(f"   → Auto-detected product page: {product_url}")

            collection_url = find_collection_url(page, url)
            if collection_url:
                print(f"   → Auto-detected collection page: {collection_url}")

            results["pages"]["product_url"] = product_url
            results["pages"]["collection_url"] = collection_url

        except Exception as e:
            results["errors"].append(f"Homepage desktop: {e}")
            print(f"   ✗ Homepage failed: {e}")

        context.close()

        # ── Laptop viewport ─────────────────────────────────────────────────
        print("\n📸 Homepage (laptop 1366×768)...")
        for vp in [VIEWPORTS[1]]:  # laptop
            ctx = browser.new_context(
                viewport={"width": vp["width"], "height": vp["height"]},
                user_agent=USER_AGENT
            )
            pg = ctx.new_page()
            try:
                pg.goto(url, wait_until="networkidle", timeout=30000)
                pg.wait_for_timeout(2000)
                path = take_screenshot(pg, output_dir, f"{vp['name']}-above-fold")
                if path:
                    results["screenshots"][f"{vp['name']}-above-fold"] = path
                    print(f"   ✓ {vp['name']}-above-fold.png")
                path = take_screenshot(pg, output_dir, f"{vp['name']}-full-page", full_page=True)
                if path:
                    results["screenshots"][f"{vp['name']}-full-page"] = path
                    print(f"   ✓ {vp['name']}-full-page.png")
            except Exception as e:
                results["errors"].append(f"{vp['name']}: {e}")
            ctx.close()

        # ── Tablet + Mobile viewports ───────────────────────────────────────
        print("\n📸 Tablet + Mobile viewports...")
        for vp in VIEWPORTS[2:]:  # tablet, mobile, mobile-small
            ctx = browser.new_context(
                viewport={"width": vp["width"], "height": vp["height"]},
                user_agent=USER_AGENT,
                is_mobile=(vp["width"] < 768),
                has_touch=(vp["width"] < 768),
            )
            pg = ctx.new_page()
            try:
                pg.goto(url, wait_until="networkidle", timeout=30000)
                pg.wait_for_timeout(2000)
                path = take_screenshot(pg, output_dir, f"{vp['name']}-above-fold")
                if path:
                    results["screenshots"][f"{vp['name']}-above-fold"] = path
                    print(f"   ✓ {vp['name']}-above-fold.png")
                path = take_screenshot(pg, output_dir, f"{vp['name']}-full-page", full_page=True)
                if path:
                    results["screenshots"][f"{vp['name']}-full-page"] = path
                    print(f"   ✓ {vp['name']}-full-page.png")
            except Exception as e:
                results["errors"].append(f"{vp['name']}: {e}")
            ctx.close()

        # ── Product page ────────────────────────────────────────────────────
        if product_url:
            print(f"\n📸 Product page...")
            for vp_name, vp in [("desktop", VIEWPORTS[0]), ("mobile", VIEWPORTS[3])]:
                is_mobile = vp["width"] < 768
                ctx = browser.new_context(
                    viewport={"width": vp["width"], "height": vp["height"]},
                    user_agent=USER_AGENT,
                    is_mobile=is_mobile,
                    has_touch=is_mobile,
                )
                pg = ctx.new_page()
                try:
                    pg.goto(product_url, wait_until="networkidle", timeout=30000)
                    pg.wait_for_timeout(2000)
                    dismiss_overlays(pg)
                    pg.wait_for_timeout(500)
                    path = take_screenshot(pg, output_dir, f"product-{vp_name}-above-fold")
                    if path:
                        results["screenshots"][f"product-{vp_name}-above-fold"] = path
                        print(f"   ✓ product-{vp_name}-above-fold.png")
                    path = take_screenshot(pg, output_dir, f"product-{vp_name}-full-page", full_page=True)
                    if path:
                        results["screenshots"][f"product-{vp_name}-full-page"] = path
                        print(f"   ✓ product-{vp_name}-full-page.png")
                except Exception as e:
                    results["errors"].append(f"Product {vp_name}: {e}")
                ctx.close()
        else:
            print("\n⚠ No product page found — skipping product screenshots")

        # ── Collection page ─────────────────────────────────────────────────
        if collection_url:
            print(f"\n📸 Collection page...")
            ctx = browser.new_context(
                viewport={"width": VIEWPORTS[0]["width"], "height": VIEWPORTS[0]["height"]},
                user_agent=USER_AGENT,
            )
            pg = ctx.new_page()
            try:
                pg.goto(collection_url, wait_until="networkidle", timeout=30000)
                pg.wait_for_timeout(2000)
                dismiss_overlays(pg)
                path = take_screenshot(pg, output_dir, "collection-desktop-above-fold")
                if path:
                    results["screenshots"]["collection-desktop-above-fold"] = path
                    print(f"   ✓ collection-desktop-above-fold.png")
                path = take_screenshot(pg, output_dir, "collection-desktop-full-page", full_page=True)
                if path:
                    results["screenshots"]["collection-desktop-full-page"] = path
                    print(f"   ✓ collection-desktop-full-page.png")
            except Exception as e:
                results["errors"].append(f"Collection: {e}")
            ctx.close()

        # ── Load timeline (desktop) ─────────────────────────────────────────
        print(f"\n📸 Load timeline (1s, 3s, 5s)...")
        ctx = browser.new_context(
            viewport={"width": VIEWPORTS[0]["width"], "height": VIEWPORTS[0]["height"]},
            user_agent=USER_AGENT,
        )
        captured = capture_load_timeline(ctx, url, output_dir, VIEWPORTS[0])
        for path in captured:
            name = Path(path).stem
            results["screenshots"][name] = path
            print(f"   ✓ {Path(path).name}")
        ctx.close()

        browser.close()

    # Save manifest
    manifest_path = output_dir / "manifest.json"
    with open(manifest_path, "w") as f:
        json.dump(results, f, indent=2)

    total = len(results["screenshots"])
    errors = len(results["errors"])
    print(f"\n✅ Capture complete: {total} screenshots saved to {output_dir}/")
    if errors:
        print(f"⚠  {errors} errors encountered (see manifest.json for details)")

    return results


# ─── CLI entry point ──────────────────────────────────────────────────────────

if __name__ == "__main__":
    parser = argparse.ArgumentParser(
        description="JewelSEO Visual Screenshot Capture — Powered by Playwright"
    )
    parser.add_argument("--url", help="Jewelry store URL to screenshot")
    parser.add_argument("--product", help="Specific product page URL (optional)")
    parser.add_argument("--check", action="store_true", help="Check if Playwright is installed")
    args = parser.parse_args()

    if args.check:
        ok = check_playwright()
        sys.exit(0 if ok else 1)

    if not args.url:
        print("Error: --url is required")
        print("Usage: python scripts/capture_screenshots.py --url https://yourstore.com")
        sys.exit(1)

    if not check_playwright():
        sys.exit(1)

    results = capture_all_screenshots(args.url, args.product)
    print(json.dumps({"status": "ok", "screenshots": len(results["screenshots"])}, indent=2))

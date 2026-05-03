#!/usr/bin/env python3
"""
Extract video source URL (m3u8) from a duomakeji.cc page.
Returns the HLS stream URL that can be used for download/playback.
"""

import json
import subprocess
import sys
import re

XB_PATH = None  # Will be resolved by the caller or fallback


def extract_video_src(page_url: str) -> dict:
    """Open a duomakeji page in xbrowser and extract the video source URL."""

    # JavaScript to find video sources
    js_code = (
        "Array.from(document.querySelectorAll('video, video source'))"
        ".map(el => ({tag: el.tagName, src: el.src||'', currentSrc: el.currentSrc||''}))"
        ".filter(x => x.src || x.currentSrc)"
    )

    # Step 1: Open the page
    result = _run_xb("open", page_url)
    if not result.get("success"):
        return {"success": False, "error": f"Failed to open page: {result.get('error')}"}

    # Step 2: Extract video source
    result = _run_xb("eval", js_code)
    if not result.get("success"):
        return {"success": False, "error": f"Failed to evaluate JS: {result.get('error')}"}

    data = result.get("data", {})
    video_elements = data.get("result", [])

    if not video_elements:
        return {"success": False, "error": "No video elements found on page"}

    sources = []
    for el in video_elements:
        src = el.get("src") or el.get("currentSrc") or ""
        if src:
            sources.append({
                "tag": el.get("tag", "VIDEO"),
                "url": src,
                "type": "m3u8" if ".m3u8" in src else "unknown",
            })

    return {
        "success": True,
        "page_url": data.get("origin", page_url),
        "sources": sources,
    }


def _run_xb(command: str, *args: str) -> dict:
    """Run an xbrowser command and parse the JSON result."""
    try:
        cmd = ["node", XB_PATH, "run", "--browser", "default",
               command, *args, "--timeout", "15000"]
        proc = subprocess.run(cmd, capture_output=True, text=True, timeout=20)
        return json.loads(proc.stdout)
    except Exception as e:
        return {"success": False, "error": str(e)}


def main():
    if len(sys.argv) < 2:
        print("Usage: python extract_video.py <duomakeji_page_url>")
        print("Example: python extract_video.py https://e.duomakeji.cc/s/5919dea1")
        sys.exit(1)

    url = sys.argv[1]

    # Validate URL domain
    if not re.search(r"duomakeji\.(cc|cn)", url):
        print("Warning: URL does not appear to be a duomakeji page. Proceeding anyway...")

    result = extract_video_src(url)

    if result["success"]:
        print(f"\nFound {len(result['sources'])} video source(s):")
        for i, src in enumerate(result["sources"]):
            print(f"  [{i + 1}] {src['url']}")
    else:
        print(f"Error: {result['error']}")
        sys.exit(1)


if __name__ == "__main__":
    # Resolve xb.cjs path
    import os
    script_dir = os.path.dirname(os.path.abspath(__file__))
    skill_dir = os.path.dirname(script_dir)

    # Try common xbrowser locations
    paths_to_try = [
        os.path.join(skill_dir, "..", "xbrowser", "scripts", "xb.cjs"),
        os.path.join(os.path.expanduser("~"), ".openclaw", "config", "skills", "xbrowser", "scripts", "xb.cjs"),
        os.path.join(os.path.expanduser("~"), ".openclaw", "workspace", "skills", "xbrowser", "scripts", "xb.cjs"),
    ]
    for p in paths_to_try:
        if os.path.exists(p):
            XB_PATH = p
            break

    if not XB_PATH:
        print("Error: Cannot find xbrowser (xb.cjs). Make sure xbrowser skill is installed.", file=sys.stderr)
        sys.exit(1)

    main()

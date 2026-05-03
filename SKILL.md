---
name: duomakeji-video-extractor
description: Extract video source URLs (m3u8/HLS streams) from duomakeji.cc / duomakeji.cn video pages. Use when the user shares a duomakeji.cc URL and wants to get the video download link or source URL for downloading/playing. Triggers on URLs containing duomakeji.cc, duomakeji.cn, s.duomakeji.cn, or e.duomakeji.cc.
---

# Duomakeji Video Extractor

Extract the raw m3u8 (HLS) stream URL from duomakeji video pages via browser automation.

## Quick Start

When a user shares a duomakeji video page URL:

1. Open the URL in xbrowser
2. Evaluate JavaScript to find the `<video>` element's `src`
3. Return the m3u8 URL

```bash
xb run open "<the_duomakeji_url>"
xb run eval "Array.from(document.querySelectorAll('video, video source')).map(el=>({src:el.src||'',currentSrc:el.currentSrc||''})).filter(x=>x.src||x.currentSrc)"
```

## Using the Script

A bundled Python script (`scripts/extract_video.py`) automates the full flow:

```bash
python scripts/extract_video.py "https://e.duomakeji.cc/s/5919dea1"
```

Output: the m3u8 stream URL(s), ready to download with ffmpeg/yt-dlp.

**Prerequisites:** xbrowser skill installed and configured, Python 3 with no extra dependencies.

## URL Patterns

Pages to handle:

| Domain | Typical URL pattern |
|--------|-------------------|
| `e.duomakeji.cc` | `https://e.duomakeji.cc/s/<id>` → redirects to video page |
| `s.duomakeji.cn` | `https://s.duomakeji.cn/LvRp...` → direct video page |

Both domains use the same video CDN (`vod.zhuikan.cn`) and embed videos via the same HTML structure.

## How the Page Works

Duomakeji video pages render a `<video>` element with `src` pointing to a `vod.zhuikan.cn` m3u8 URL with an `auth_key` parameter. The auth_key is time-limited — extract and use it promptly.

No login or cookies are required to access the video stream.

## After Extraction

The extracted m3u8 URL can be:
- Opened directly in VLC / PotPlayer for playback
- Downloaded with: `ffmpeg -i "<m3u8_url>" -c copy output.mp4`
- Downloaded with: `yt-dlp "<m3u8_url>"`

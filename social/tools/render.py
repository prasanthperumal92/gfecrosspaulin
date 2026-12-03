#!/usr/bin/env python3
"""Render social posts to PNG and reels to MP4 from social/posts.js.

    python3 social/tools/render.py              # everything
    python3 social/tools/render.py 03-uv-test   # only ids containing this text

Images go to social/out/images/<post>-<format>.png, reels to social/out/video/<reel>-<format>.mp4.
Needs Google Chrome (or CHROME=/path/to/chrome) and ffmpeg for reels.
"""
import json, os, shutil, subprocess, sys
from pathlib import Path
from urllib.parse import urlencode

SOCIAL = Path(__file__).resolve().parent.parent
OUT = SOCIAL / "out"
SIZES = {"square": (1080, 1080), "portrait": (1080, 1350), "story": (1080, 1920), "landscape": (1200, 675)}
FPS, FADE = 30, 0.5


def chrome():
    for c in [os.environ.get("CHROME"), "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
              shutil.which("google-chrome"), shutil.which("chromium"), shutil.which("chrome")]:
        if c and Path(c).exists():
            return c
    sys.exit("Chrome not found. Set CHROME=/path/to/chrome")


def load():
    text = (SOCIAL / "posts.js").read_text(encoding="utf-8")
    return json.loads(text.split("=", 1)[1].strip().rstrip(";"))


def shoot(browser, params, fmt, dest):
    w, h = SIZES[fmt]
    url = (SOCIAL / "card.html").as_uri() + "?" + urlencode({**params, "format": fmt})
    dest.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run([browser, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                    "--allow-file-access-from-files", "--virtual-time-budget=4000",
                    f"--window-size={w},{h}", f"--screenshot={dest}", url],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    print("  ", dest.relative_to(SOCIAL))


def make_video(frames, durations, dest):
    """Join still frames into an H.264 MP4 with crossfades between scenes."""
    cmd = ["ffmpeg", "-y", "-loglevel", "error"]
    for f, d in zip(frames, durations):
        cmd += ["-loop", "1", "-framerate", str(FPS), "-t", str(d + FADE), "-i", str(f)]
    chain, last, offset = [], "[0:v]", 0.0
    for i in range(1, len(frames)):
        offset += durations[i - 1]
        chain.append(f"{last}[{i}:v]xfade=transition=fade:duration={FADE}:offset={offset:.2f}[v{i}]")
        last = f"[v{i}]"
    chain.append(f"{last}format=yuv420p[out]")
    cmd += ["-filter_complex", ";".join(chain), "-map", "[out]", "-r", str(FPS),
            "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-movflags", "+faststart", str(dest)]
    subprocess.run(cmd, check=True)
    print("  ", dest.relative_to(SOCIAL), f"({sum(durations) + FADE:.1f} s)")


def main():
    only = sys.argv[1] if len(sys.argv) > 1 else ""
    data, browser = load(), chrome()

    for post in data["posts"]:
        if only not in post["id"]:
            continue
        print(post["id"])
        for fmt in post.get("formats", SIZES):
            shoot(browser, {"post": post["id"]}, fmt, OUT / "images" / f"{post['id']}-{fmt}.png")

    for reel in data["reels"]:
        if only not in reel["id"]:
            continue
        if not shutil.which("ffmpeg"):
            sys.exit("ffmpeg not found (brew install ffmpeg)")
        print(reel["id"])
        durations = [s["duration"] for s in reel["scenes"]]
        for fmt in reel.get("formats", ["story"]):
            frames = []
            for i in range(len(reel["scenes"])):
                f = OUT / "video" / "frames" / f"{reel['id']}-{fmt}-{i:02d}.png"
                shoot(browser, {"reel": reel["id"], "scene": i}, fmt, f)
                frames.append(f)
            make_video(frames, durations, OUT / "video" / f"{reel['id']}-{fmt}.mp4")


if __name__ == "__main__":
    main()

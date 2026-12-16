"""본문 애니메이션 HTML을 GIF로 저장한다.

HTML은 ?from=<첫 프레임>&count=<개수>&step=<간격 ms> 로 열면 프레임을 세로로 쌓아 그려야 한다.
사용: python images/src/make-gif.py 02-orchestration 836 17000
"""
import subprocess
import sys
import tempfile
from pathlib import Path

from PIL import Image, ImageChops

CHROME = r"C:\Program Files\Google\Chrome\Application\chrome.exe"
WIDTH, SCALE, STEP, PER_SHEET = 720, 1.5, 100, 8

name, height, end = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
src = Path(__file__).resolve().parent / f"{name}.html"
out = src.parent.parent / f"{name}.gif"
total = end // STEP
w, h = round(WIDTH * SCALE), round(height * SCALE)

frames = []
with tempfile.TemporaryDirectory(ignore_cleanup_errors=True) as tmp:
    for start in range(0, total, PER_SHEET):
        count = min(PER_SHEET, total - start)
        png = Path(tmp) / f"{start}.png"
        subprocess.run([
            CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            f"--force-device-scale-factor={SCALE}", f"--user-data-dir={tmp}\\chrome",
            f"--window-size={WIDTH},{height * count}", "--virtual-time-budget=3000",
            f"--screenshot={png}", f"{src.as_uri()}?from={start}&count={count}&step={STEP}",
        ], check=True, capture_output=True)
        with Image.open(png) as sheet:
            sheet = sheet.convert("RGB")
            frames += [sheet.crop((0, h * i, w, h * (i + 1))) for i in range(count)]

# 같은 프레임은 합치고, 색 흔들림이 없게 모든 프레임이 팔레트 하나를 쓴다
kept, durations = [], []
for f in frames:
    if kept and f.tobytes() == kept[-1].tobytes():
        durations[-1] += STEP
    else:
        kept.append(f)
        durations.append(STEP)
picks = [kept[len(kept) * i // 6] for i in range(6)]
mix = Image.new("RGB", (w, h * len(picks)))
for i, f in enumerate(picks):
    mix.paste(f, (0, h * i))
palette = mix.quantize(colors=255)
flat = [f.quantize(palette=palette, dither=Image.Dither.NONE) for f in kept]
# 앞 프레임과 같은 픽셀은 투명(255번)으로 두어 용량을 줄인다
gif = [flat[0]]
for prev, cur in zip(flat, flat[1:]):
    r, g, b = ImageChops.difference(prev.convert("RGB"), cur.convert("RGB")).split()
    same = ImageChops.lighter(ImageChops.lighter(r, g), b).point(lambda v: 255 if v == 0 else 0)
    cur = cur.copy()
    cur.paste(255, mask=same)
    gif.append(cur)
gif[0].save(out, save_all=True, append_images=gif[1:], duration=durations, loop=0, optimize=False, transparency=255, disposal=1)
print(f"{out} {w}x{h} frames={len(kept)} {sum(durations) / 1000}s {out.stat().st_size / 1024:.0f}KB")

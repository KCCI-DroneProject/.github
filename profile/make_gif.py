"""architecture.svg의 실선(class="flow")을 따라 점이 흐르는 architecture.gif를 만든다.

실행: python3 make_gif.py  (rsvg-convert, ImageMagick 필요)
"""
import re
import subprocess
import tempfile
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).parent
FRAMES = 20
DELAY = 6  # 1/100초
SPACING = 60  # 점 사이 간격(px)


def points(d):
    """M, H, V 명령만 쓰는 경로를 꼭짓점 목록으로 바꾼다."""
    x = y = 0.0
    result = []
    for command, args in re.findall(r"([MHV])([\d. ]+)", d):
        values = [float(v) for v in args.split()]
        if command == "M":
            x, y = values
        elif command == "H":
            x = values[0]
        else:
            y = values[0]
        result.append((x, y))
    return result


def dots(vertices, phase):
    segments = [(a, b, abs(b[0] - a[0]) + abs(b[1] - a[1])) for a, b in zip(vertices, vertices[1:])]
    total = sum(length for *_, length in segments)
    count = max(1, round(total / SPACING))
    for i in range(count):
        distance = (i + phase) * total / count
        for (ax, ay), (bx, by), length in segments:
            if distance <= length:
                t = distance / length
                yield ax + (bx - ax) * t, ay + (by - ay) * t
                break
            distance -= length


svg = (HERE / "architecture.svg").read_text(encoding="utf-8")
paths = [points(d) for d in re.findall(r'<path class="flow" d="([^"]+)"', svg)]
with tempfile.TemporaryDirectory() as folder:
    sources = []
    for n in range(FRAMES):
        circles = "".join(
            f'<circle cx="{x:.1f}" cy="{y:.1f}" r="6" fill="#ef5b2b"/>'
            for path in paths
            for x, y in dots(path, n / FRAMES)
        )
        source = Path(folder, f"{n:02}.svg")
        source.write_text(svg.replace("</svg>", circles + "</svg>"), encoding="utf-8")
        sources.append(source)
    frames = [source.with_suffix(".png") for source in sources]
    with ThreadPoolExecutor(max_workers=3) as pool:
        list(pool.map(lambda s, f: subprocess.run(["rsvg-convert", s, "-o", f], check=True), sources, frames))
    subprocess.run(
        ["magick", "-delay", str(DELAY), "-loop", "0", *frames, "+dither", "-colors", "256",
         "-layers", "Optimize", HERE / "architecture.gif"],
        check=True,
    )

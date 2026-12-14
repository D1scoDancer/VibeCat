"""Pack the VibeCat pose sheets into a Codex CLI pet. Requires Pillow."""
import json
import math
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parent
PET = ROOT / "vibecat"
W, H = 192, 208
STATES = ("idle", "running-right", "running-left", "waving", "jumping",
          "failed", "waiting", "running", "review")


def poses(name, xs, ys, *, alpha_cutoff=140):
    """Use the transparent gutters between poses, which vary across source sheets."""
    with Image.open(ROOT / "artwork" / f"{name}.png") as sheet:
        assert sheet.size == (xs[-1], ys[-1]) and sheet.mode == "RGBA"
        # Exclude faint alpha residue outside the character before downsampling.
        sheet.putalpha(sheet.getchannel("A").point(lambda a: a if a > alpha_cutoff else 0))
        result = []
        for y, bottom in zip(ys, ys[1:]):
            for x, right in zip(xs, xs[1:]):
                cell = sheet.crop((x, y, right, bottom))
                box = cell.getbbox()
                assert box and 0 < box[0] < box[2] < cell.width and 0 < box[1] < box[3] < cell.height
                result.append(cell.crop(box))
        return result


def frame(pose, lift=0, dx=0, scale=0.714, *, left=None):
    sprite = pose.resize(tuple(round(d * scale) for d in pose.size), Image.Resampling.LANCZOS)
    x = (W - sprite.width) // 2 + dx if left is None else left
    y = H - 3 - lift - sprite.height
    assert 0 < x and x + sprite.width < W and y > 0
    cell = Image.new("RGBA", (W, H))
    cell.paste(sprite, (x, y))
    return cell


def animations():
    idle = poses("idle", [0, 512, 1024, 1536], [0, 512, 1024], alpha_cutoff=205)
    r = poses("reactions", [0, 330, 630, 948, 1254], [0, 307, 622, 935, 1254])
    a = poses("activity", [0, 316, 630, 948, 1254], [0, 318, 623, 936, 1254])
    g = poses("gait", [0, 322, 618, 912, 1254], [0, 318, 610, 910, 1254])
    n = poses("inbetweens", [0, 320, 638, 945, 1254], [0, 306, 622, 936, 1254])
    q = poses("gestures", [0, 320, 630, 948, 1254], [0, 310, 625, 940, 1254])
    # Register to the left headphone, so the moving tail cannot shift the face.
    yield [frame(p, scale=0.435, left=21) for p in idle]
    for start in (0, 8):
        yield [frame(g[start + i], lift, scale=0.664)
               for i, lift in enumerate((9, 0, 0, 0, 0, 4, 13, 18))]
    yield [frame(r[i], dx=dx) for i, dx in [(4, 3), (5, 0), (6, -8), (7, -1)]]
    yield [frame(a[i], lift, scale=0.67) for i, lift in [(0, 0), (1, 11), (2, 23), (1, 11), (3, 0)]]
    yield [frame(r[i], dx=dx) for i, dx in [(0, 1), (8, 1), (9, -2), (10, -3),
                                             (11, -1), (10, -3), (9, -2), (8, 1)]]
    yield [frame(q[i], dx=dx) for i, dx in [(0, 0), (2, -4), (3, -5), (5, -4), (6, -4), (7, -5)]]
    yield [frame(n[i], scale=0.74) for i in (8, 9, 10, 12, 13, 14)]
    yield [frame(q[i], dx=-4) for i in (9, 10, 11, 13, 14, 15)]


def main():
    rows = list(animations())
    assert list(map(len, rows)) == [6, 8, 8, 4, 5, 8, 6, 6, 6]
    atlas = Image.new("RGBA", (8 * W, 9 * H))
    for y, row in enumerate(rows):
        for x, cell in enumerate(row):
            atlas.paste(cell, (x * W, y * H))
    # Clear hidden RGB introduced by resampling before lossless WebP encoding.
    atlas.paste((0, 0, 0, 0), mask=atlas.getchannel("A").point(lambda a: 0 if a else 255))
    atlas.save(PET / "spritesheet.webp", lossless=True, exact=True, method=6)
    with Image.open(PET / "spritesheet.webp") as decoded:
        assert decoded.convert("RGBA").tobytes() == atlas.tobytes()

    # Play the manifest's actual tracks so the preview matches the CLI timing.
    tracks = json.loads((PET / "pet.json").read_text(encoding="utf-8"))["animations"]
    fps = tracks["idle"]["fps"]
    timeline = []
    for i, name in enumerate(STATES):
        track = tracks[name]
        assert track["fps"] == fps and track["frames"]
        assert all(i * 8 <= k < i * 8 + len(rows[i]) for k in track["frames"])
        timeline.append([rows[i][k % 8] for k in track["frames"]])
    frames = []
    for t in range(math.lcm(*map(len, timeline))):
        page = Image.new("RGB", (W * 3, H * 3), "#1b1c2b")
        for i, track in enumerate(timeline):
            cell = track[t % len(track)]
            page.paste(cell, (i % 3 * W, i // 3 * H), cell)
        frames.append(page)
    frames[0].save(ROOT / "vibecat-preview.gif", save_all=True, append_images=frames[1:],
                   duration=round(1000 / fps), loop=0)
    with ZipFile(ROOT / "VibeCat-codex.zip", "w") as archive:
        for name in ("pet.json", "spritesheet.webp"):
            archive.write(PET / name, f"vibecat/{name}")


if __name__ == "__main__":
    main()

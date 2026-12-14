"""Pack the three VibeCat pose sheets into a Codex CLI pet. Requires Pillow."""
from pathlib import Path
from zipfile import ZipFile

from PIL import Image

ROOT = Path(__file__).resolve().parent
PET = ROOT / "vibecat"
W, H = 192, 208


def poses(name, xs, ys):
    """Use the transparent gutters between poses, which vary across source sheets."""
    with Image.open(ROOT / "artwork" / f"{name}.png") as sheet:
        assert sheet.size == (1254, 1254) and sheet.mode == "RGBA"
        # Exclude faint alpha residue outside the character before downsampling.
        sheet.putalpha(sheet.getchannel("A").point(lambda a: a if a > 140 else 0))
        result = []
        for y, bottom in zip(ys, ys[1:]):
            for x, right in zip(xs, xs[1:]):
                cell = sheet.crop((x, y, right, bottom))
                box = cell.getbbox()
                assert box and 0 < box[0] < box[2] < cell.width and 0 < box[1] < box[3] < cell.height
                result.append(cell.crop(box))
        return result


def frame(pose, lift=0, dx=0, scale=0.635):
    sprite = pose.resize(tuple(round(d * scale) for d in pose.size), Image.Resampling.LANCZOS)
    x = (W - sprite.width) // 2 + dx
    y = H - 9 - lift - sprite.height
    assert 0 < x and x + sprite.width < W and y > 0
    cell = Image.new("RGBA", (W, H))
    cell.paste(sprite, (x, y))
    return cell


def animations():
    r = poses("reactions", [0, 330, 630, 948, 1254], [0, 307, 622, 935, 1254])
    a = poses("activity", [0, 316, 630, 948, 1254], [0, 318, 623, 936, 1254])
    g = poses("gait", [0, 322, 618, 912, 1254], [0, 318, 610, 910, 1254])
    # Each row has a shared scale. The jumps and gallops register above the floor.
    yield [frame(r[i]) for i in (0, 1, 2, 1, 0, 3)]
    for start in (0, 8):
        yield [frame(g[start + i], lift, scale=0.628)
               for i, lift in enumerate((6, 0, 0, 0, 0, 3, 10, 15))]
    yield [frame(r[4]), frame(r[5]), frame(r[6], dx=-7), frame(r[7])]
    yield [frame(a[0]), frame(a[1], 9), frame(a[2], 23), frame(a[1], 9), frame(a[3])]
    yield [frame(r[i]) for i in (0, 8, 9, 10, 11, 10, 9, 8)]
    yield [frame(r[i]) for i in (15, 12, 13, 14, 13, 12)]
    yield [frame(a[i]) for i in (4, 5, 6, 7, 4, 7)]
    yield [frame(a[i]) for i in (11, 8, 9, 10, 9, 8)]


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

    # Show each animation in its own tile, in row-major order.
    frames = []
    for t in range(24):
        page = Image.new("RGB", (W * 3, H * 3), "#1b1c2b")
        for i, row in enumerate(rows):
            period = (12, 8, 8, 8, 12, 12, 12, 6, 12)[i]
            index = (t % period) * len(row) // period
            cell = row[index]
            page.paste(cell, (i % 3 * W, i // 3 * H), cell)
        frames.append(page)
    frames[0].save(ROOT / "vibecat-preview.gif", save_all=True, append_images=frames[1:],
                   duration=110, loop=0)
    with ZipFile(ROOT / "VibeCat-codex.zip", "w") as archive:
        for name in ("pet.json", "spritesheet.webp"):
            archive.write(PET / name, f"vibecat/{name}")


if __name__ == "__main__":
    main()

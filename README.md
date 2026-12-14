<p align="center">
  <img src="concepts/kitten-v2.png" width="196" alt="VibeCat in white headphones and a pink bow">
</p>
<h1 align="center">VibeCat for Codex CLI</h1>

[Русский](README.ru.md) · [Download VibeCat](https://github.com/D1scoDancer/VibeCat/releases/latest/download/VibeCat-codex.zip) · [All releases](https://github.com/D1scoDancer/VibeCat/releases)

VibeCat is a low-poly ginger kitten in white headphones and a pink bow. While Codex works, VibeCat types along. When the task is done, out comes the magnifying glass.

## Install

1. Download and unzip [VibeCat-codex.zip](https://github.com/D1scoDancer/VibeCat/releases/latest/download/VibeCat-codex.zip).
2. Copy the entire `vibecat` folder into `~/.codex/pets/`. If you set `CODEX_HOME`, use `$CODEX_HOME/pets/` instead.
3. In an interactive Codex CLI session, enter `/pets vibecat`. Use `/pets` to browse installed pets or `/pets off` to hide the pet.

On macOS or Linux, you can run these commands from the extracted folder or the root of a repository clone.

```sh
dest="${CODEX_HOME:-$HOME/.codex}/pets/vibecat"
mkdir -p "$dest"
cp -i vibecat/pet.json vibecat/spritesheet.webp "$dest/"
```

## Update

Download the latest release or run `git pull --ff-only` in your clone. Repeat the copy step on each computer and replace **both files**. Then enter `/pets vibecat` again. The command selects the local copy. It doesn't download updates.

## What the kitten does

| Codex CLI status | VibeCat |
| --- | --- |
| Idle | Blinks and swishes its tail |
| Working | Types with both paws |
| Needs input | Tilts its head and raises a paw |
| Ready | Inspects the result with a magnifying glass |
| Error | Lowers its head and closes its eyes |

The preview below also shows running left and right, waving, and jumping. These four animations are included in the sprite sheet for clients that support them.

![VibeCat showing all nine animations, including typing, waving, and inspecting the result](vibecat-preview.gif)

## Troubleshooting

If you see `Failed to load pet`, check that the folder is named `vibecat` in lowercase. It should contain `pet.json` and `spritesheet.webp` directly, without a second `vibecat` folder inside.

If the kitten doesn't appear, try iTerm2 3.6 or later or a terminal with Kitty graphics or Sixel support. Try running Codex outside tmux or Zellij. See the [terminal pets guide](https://learn.chatgpt.com/docs/pets#choose-a-terminal-pet).

## Build from source

The [artwork](artwork) folder contains the source poses and prompts based on the [chosen concept](concepts/kitten-v2.png). Run the following command at the repository root with [uv](https://docs.astral.sh/uv/) installed.

```sh
uv run --with pillow==13.0.0 python build.py
```

[build.py](build.py) packs 57 frames into a 1536 × 1872 WebP sprite sheet and rebuilds the preview GIF and the release ZIP.

## Credits

VibeCat is a fork of [Snikimonkd/peka](https://github.com/Snikimonkd/peka). It uses Peka’s package layout. The kitten is fan art inspired by the headphones cat meme. The release ZIP contains only VibeCat's manifest and sprite sheet.

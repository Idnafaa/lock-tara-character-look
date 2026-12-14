# SPDX-License-Identifier: MIT
"""Lock the Character, Lock the Look.

Writes one reusable AI-video formula (at most 1,000 characters) that
keeps an original animated character, her voice, and the finish
identical from the first shot to the export.
"""

import os

FORMULA = (
    "TARA LOCK\n"
    "1 REF SHEET: Tara,11, round face, teal bob+silver crescent pin L, amber "
    "eyes, 3 freckles R cheek, palette mustard coat/indigo shorts/red boots, "
    "4-head body. Front/side/back, 6 faces/4 poses/hands; freeze ref.png, "
    "no text-only.\n"
    "2 SHOT: [ref.png+anchors verbatim]+[action]+[size/lens/angle/move]+"
    "[place/time/light]+'flat cel, bold outline'; neg: extra fingers, "
    "hair/outfit swap, text, morph, flicker. Seed4217, ref.8, LoRA/adapter.7, "
    "denoise.35, img2vid approved keyframe, max5s, start=prior last frame.\n"
    "3 CONTINUITY ledger: wardrobe, props, background, eyeline, direction; "
    "1 change/retry.\n"
    "4 SOUND: voice Tara v1: clone clean 60s, +2st, 150wpm; record "
    "first, max12 words, .3s pauses; lip-sync final audio, check p/b/m. "
    "Mix dialogue-16/ambience-24/music-28 LUFS, duck music 6dB; SFX on action.\n"
    "5 FINISH: deflicker, inpaint artifacts, 12-24fps, upscale2x "
    "last; 1080x1920 H.264 CRF18 AAC192k. FIX drift: raise ref/LoRA, lower "
    "motion; flicker: lock seed/light; lip slip: re-time/shorten line."
)


def output_path() -> str:
    """Resolve where entry.txt belongs in this run's sandbox."""
    for var in ("MAKEFUN_OUTPUT_DIR", "OUTPUT_DIR"):
        folder = os.environ.get(var)
        if folder:
            return os.path.join(folder, "entry.txt")
    return "/output/entry.txt"


def write_entry(path: str | None = None) -> str:
    """Write the formula to ``path`` and return it, gate-checked."""
    if not 1 <= len(FORMULA) <= 1000:
        raise ValueError(f"formula is {len(FORMULA)} characters, gate is 1-1000")
    target = path or output_path()
    folder = os.path.dirname(target)
    if folder:
        os.makedirs(folder, exist_ok=True)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(FORMULA + "\n")
    return FORMULA


def main() -> None:
    print(write_entry())


if __name__ == "__main__":
    main()

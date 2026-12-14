#!/usr/bin/env python3
"""Lock the Character, Lock the Look — make.fun entry program.

Writes the entry text to $MAKEFUN_OUTPUT_DIR/entry.txt (default /output)
and verifies it by reading it back.
"""

import os
import sys

ENTRY = """CHARACTER PASSPORT + GATE LEDGER
Deliver: identity/voice sheets, shot list, ref-vs-shot sheet, gate log.
1 LOCK Mika, cyborg botanist: scar over left eyebrow, neon-pink undercut, jade trench #0E7C66, brass glove, 1:7. Anchors verbatim every pose; identity ref ≠ style ref. identity→style→seed (seed≠identity). No LoRA: dual-ref + frame-chain.
2 CONTINUITY: wardrobe/props/background locked; last frame N=first N+1; same direction/light/camera.
3 VOICE MIKA-01: warm alto, Kyoto accent, 145wpm. Dialogue locked before lip-sync; check phonemes; rain/synth ducked under speech, SFX on action.
4 TEMPLATE: [Mika anchors]+[action]+[35mm eye-level]+[neon rain]+[anime-real] NEGATIVE: drift, extra fingers, outfit/colour change, flicker.
5 GATES: face/scar/hair ≥90%, palette/prop exact, same voice, lip-sync ≤2 frames. Fail=reject shot. Drift→identity weight↑; flicker→deflicker; recheck gate.
6 FINISH: upscale 1080p, interpolate 24fps, fix artifacts, H.264 1080×1920, AAC −14 LUFS."""


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)

    with open(path, "r", encoding="utf-8") as fh:
        back = fh.read()

    if back != ENTRY:
        print("FAIL: read-back does not match ENTRY", file=sys.stderr)
        return 1
    if not 1 <= len(back) <= 1000:
        print(f"FAIL: entry length {len(back)} outside 1-1000", file=sys.stderr)
        return 1
    for marker in (
        "CHARACTER PASSPORT",
        "1 LOCK",
        "2 CONTINUITY",
        "3 VOICE",
        "4 TEMPLATE",
        "5 GATES",
        "6 FINISH",
    ):
        if marker not in back:
            print(f"FAIL: missing section {marker}", file=sys.stderr)
            return 1
    for slot in ("[Mika anchors]", "[action]", "[35mm eye-level]", "NEGATIVE:"):
        if slot not in back:
            print(f"FAIL: missing template slot {slot}", file=sys.stderr)
            return 1

    print(f"OK: wrote {path} ({len(back)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())

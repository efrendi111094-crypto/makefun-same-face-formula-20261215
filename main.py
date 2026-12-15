#!/usr/bin/env python3
"""Same-face AI image formula: one locked character, three scenes.

Assembles entry.txt from structured parts (lock / template / scenes /
checklist), validates completeness and the 1-1000 character gate, writes
to $MAKEFUN_OUTPUT_DIR (or /output), then read-back verifies the file.
Stdlib only, fully deterministic.
"""
import os
import sys
from pathlib import Path

GATE_MIN = 1
GATE_MAX = 1000

# --- 1. The lock: pasted verbatim into every generation. Never edited. ---
LOCK = {
    "character": (
        "Mara Vale, 34, oval face, tan skin, almond eyes, straight brows, "
        "left-cheek mole, black wavy shoulder hair, right-brow scar"
    ),
    "style": "photoreal, 50mm, natural skin, teal-amber palette",
    "light": "soft window key left, gentle fill, no flash",
}

# --- 2. The template: only the {slots} change between images. ---
TEMPLATE = (
    '"{LOCK} Scene:{place}. Action:{verb}. Wardrobe:{outfit}. '
    'Mood:{mood}. Camera:{shot}. Same face always; '
    'change scene/action/wardrobe only."'
)
REQUIRED_SLOTS = ("{LOCK}", "{place}", "{verb}", "{outfit}", "{mood}", "{shot}")

# --- 3. Same Mara, three scenes: every slot filled, lock untouched. ---
SCENES = [
    ("A", "rainy Kyoto alley dawn", "clear umbrella",
     "mustard coat", "quiet wonder", "waist-up"),
    ("B", "sunny Lisbon tram", "laughing at map",
     "white linen", "bright ease", "medium"),
    ("C", "dim jazz club", "chin on sax case",
     "black turtleneck", "tired calm", "close-up"),
]

# --- 4. Quality checklist: the three ways consistency usually breaks. ---
CHECKLIST = [
    "Likeness drift: eyes/mole/scar/hair match?",
    "Light mismatch: key side/softness same?",
    "Palette creep: teal-amber only, no neon?",
]


def build_entry() -> str:
    lines = [
        "SAME FACE, ANY SCENE - AI image formula",
        "1) LOCK (paste verbatim always)",
        f"Character: {LOCK['character']}.",
        f"Style: {LOCK['style']}.",
        f"Light: {LOCK['light']}.",
        "2) TEMPLATE (slots only; same seed/reference)",
        TEMPLATE,
        "3) SAME MARA x3 (place|verb|outfit|mood|camera)",
    ]
    for tag, place, verb, outfit, mood, shot in SCENES:
        lines.append(f"{tag}. {place}|{verb}|{outfit}|{mood}|{shot}")
    lines.append("4) CHECK BEFORE KEEPING")
    lines += [f"[ ] {item}" for item in CHECKLIST]
    lines.append("Fix one variable, re-roll; face moved = LOCK edited.")
    return "\n".join(lines)


def validate(text: str) -> None:
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(f"gate: {len(text)} chars, need {GATE_MIN}-{GATE_MAX}")
    if len(SCENES) != 3:
        raise ValueError("need exactly 3 scenes")
    if len({scene[1] for scene in SCENES}) != 3:
        raise ValueError("scenes must be three different places")
    if len(CHECKLIST) != 3:
        raise ValueError("checklist must cover drift, light, and palette")
    for scene in SCENES:
        if len(scene) != 6 or not all(part.strip() for part in scene):
            raise ValueError(f"scene incomplete: {scene!r}")
    for slot in REQUIRED_SLOTS:
        if slot not in TEMPLATE:
            raise ValueError(f"template missing slot {slot}")
    for keyword in ("Likeness drift", "Light mismatch", "Palette creep"):
        if keyword not in text:
            raise ValueError(f"checklist missing {keyword}")
    for part in LOCK.values():
        if part not in text:
            raise ValueError("lock text missing from entry")


def main() -> int:
    text = build_entry()
    validate(text)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_text(text, encoding="utf-8")
    read_back = out_path.read_text(encoding="utf-8")
    if read_back != text:
        raise RuntimeError("read-back mismatch")
    validate(read_back)
    print(f"OK {out_path} {len(text)} chars (gate {GATE_MIN}-{GATE_MAX})")
    return 0


if __name__ == "__main__":
    sys.exit(main())

"""Scene-Locked: The Milo Animation Formula.

Writes the production formula for AI animation video of Milo the
Orange Cat and the Rain Lantern to /output/entry.txt.
"""
import os

FORMULA = (
    "MILO LOCK (repeat verbatim in every scene prompt): Milo, small orange "
    "tabby, round face, white chest patch, green eyes, torn left ear, red "
    "scarf. SOUND LOCK: steady rain patter -18dB, lantern hum 120Hz drone "
    "swelling as the lantern brightens, "
    "sparse piano+strings 72bpm, no dialogue, one soft meow per scene. "
    "VISUAL LOCK: teal-blue night, amber lantern light, wet cobblestones "
    "reflect the glow; camera eye-level 35mm, slow dolly-in. "
    "WORKFLOW: same ref image + locked seed 4317 every clip, never re-roll; "
    "Kling 2.1, 4s, 24fps, "
    "16:9, motion 5/10, slow dolly-in; negative: extra limbs, changing fur, "
    "text, watermark; upscale 4K, grade teal shadows/amber highlights. "
    "SCENES: 1) Rainy street, Milo under awning, lantern unlit. 2) Alley, "
    "follows the glow, lantern flickers on. 3) Rooftop, lantern lit, rain "
    "eases, amber glow fills frame. CHECK: first frame of every clip vs the "
    "ref image - same cat, scarf, hum and grade, or reshoot before the next "
    "scene."
)


def main():
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    text = FORMULA.strip()
    assert 1 <= len(text) <= 1000, f"formula is {len(text)} chars, gate is 1-1000"
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")


if __name__ == "__main__":
    main()

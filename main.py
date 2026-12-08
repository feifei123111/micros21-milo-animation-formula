"""Scene-Locked: The Milo Animation Formula.

Writes the animation formula for Milo the Orange Cat and the Rain
Lantern — prompt template, workflow, tool chain with settings, and
scene-by-scene application — to /output/entry.txt.
Contest limit: 1-1000 characters.
"""

import os


def lock():
    return (
        "MILO FORMULA. LOCK (paste in every prompt): Milo, stocky "
        "orange tabby, round face, big amber eyes, white chest patch, "
        "short tail with dark tip; seed 7; style: soft 3D storybook, "
        "warm amber light, gentle grain."
    )


def template():
    return (
        " TEMPLATE: [LOCK] + [SCENE] + [ACTION] + [CAMERA 35mm "
        "eye-level slow push-in] + [MOOD quiet wonder]."
    )


def workflow():
    return (
        " WORKFLOW: 1) character sheet: front/side/close-up stills "
        "2) storyboard 6 beats: rain street to lantern glow to "
        "lantern lights 3) keyframes with LOCK+seed 7 4) img2vid "
        "24fps, motion 3/10 5) upscale+denoise."
    )


def tools():
    return (
        " TOOLS: Midjourney --style raw --s 50 stills; Runway "
        "Gen-4/Kling 1.6, cfg 5, 5s clips, motion brush on rain+flame "
        "only; CapCut: cut on action, 0.8s holds."
    )


def sound():
    return (
        " SOUND: rain bed -18dB, lantern hum 220Hz, soft paw foley; "
        "no music until the lantern lights, then one chime."
    )


def scenes():
    return (
        " SCENES: S1 Milo shakes rain off in the street; S2 follows "
        "the glow; S3 lantern lights, eyes widen; S4 sits beneath "
        "it as rain hushes."
    )


def check():
    return (
        " CHECK: same tail tip, patch, amber grade in every frame "
        "before export."
    )


def build_entry():
    return (
        lock()
        + template()
        + workflow()
        + tools()
        + sound()
        + scenes()
        + check()
    )


def main():
    entry = build_entry()
    assert 1 <= len(entry) <= 1000, f"entry is {len(entry)} chars"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(entry)


if __name__ == "__main__":
    main()

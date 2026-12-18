"""Write one short DIY perfume recipe to /output/entry.txt."""

import os

LINES = [
    "Lavender at Dusk: original Libre-inspired 10.00g spray, not the proprietary formula.",
    "Bright citrus-lavender over vanilla musk. Use a 0.01g scale, cosmetic-grade oils.",
    "Top: lavender oil 0.25g, mandarin oil 0.25g, blackcurrant bud absolute 0.05g, petitgrain oil 0.10g.",
    "Heart: lavender absolute 0.15g, orange blossom absolute 0.20g, jasmine absolute 0.15g.",
    "Base: cosmetic musk 0.15g, vanilla oleoresin 0.10g, cedarwood oil 0.05g, ambergris-style accord 0.05g.",
    "Perfumer's alcohol 8.50g. Total 10.00g, one small bottle.",
]

LINES += [
    "Mix: weigh base, heart, then top into a clean 10ml spray bottle; add alcohol, cap, shake 30 seconds.",
    "Macerate: rest in a dark cupboard 14 days, shaking 10 seconds daily, then spray.",
    "Patch test: dab inside one elbow, wait 24 hours; do not use if it itches or reddens.",
]


def main() -> None:
    text = "\n".join(LINES) + "\n"
    assert 1 <= len(text) <= 800, len(text)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()

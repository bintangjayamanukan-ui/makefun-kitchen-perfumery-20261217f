import os
from pathlib import Path

ENTRY = """Kitchen Libre-inspired perfume (original, not the proprietary formula)
Makes one small 10.00 g bottle. Use cosmetic-grade oils/accords; weigh all in grams on a 0.01 g scale:
Top: lavender 0.25 g, mandarin 0.20 g, blackcurrant 0.10 g, petitgrain 0.15 g.
Heart: lavender 0.30 g, orange blossom 0.30 g, jasmine 0.15 g.
Base: musk 0.20 g, vanilla 0.15 g, cedar 0.10 g, ambergris 0.05 g.
Perfumer's alcohol 8.05 g.
Mix: put a clean glass spray bottle on the scale, tare it, add base, heart, then top oils, swirling after each group. Add the alcohol last, cap, and shake gently for 30 seconds.
Maceration: rest dark and cool 7 days, shaking once daily; then spray.
Patch test: spray once on inner forearm and wait 24 hours; wash off and do not use it if burning, itching, or redness appears.
"""

def main():
    assert 1 <= len(ENTRY) <= 800
    for name in ("lavender", "mandarin", "blackcurrant", "petitgrain",
                 "orange blossom", "jasmine", "musk", "vanilla",
                 "cedar", "ambergris", "Patch test"):
        assert name in ENTRY, name
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")

if __name__ == "__main__":
    main()

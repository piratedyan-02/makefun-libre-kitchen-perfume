#!/usr/bin/env python3
"""Write entry text to /output/entry.txt.
Entry for make.fun bounty "Kitchen Perfumery: An Inspired-by Libre Recipe" ($2, https://make.fun/bounty/u-goldbars-kitchen-perfumery-an-inspired-by-libre-d56d791e), by @piratedyan-02.
Gate: 1 to 800 characters. 615 characters, fixed and deterministic.
"""
import os
from pathlib import Path
LINE = "Libre-inspired kitchen perfume (10 g): top — lavender oil 0.6 g, mandarin oil 0.5 g, blackcurrant bud absolute 0.2 g, petitgrain oil 0.3 g; heart — lavender oil 0.4 g, orange blossom absolute 0.4 g, jasmine absolute 0.3 g; base — synthetic musk 0.6 g, vanilla extract (10-fold) 0.4 g, cedarwood oil 0.3 g; perfumer's alcohol 6.0 g. Stir oils into alcohol in a clean glass bottle, cap, rest dark 14 days, shaking daily; chill 24 hours, filter through coffee paper, rest 3 more days. Patch-test one drop inside elbow, wait 24 hours; stop if itching or redness. Original inspired-by blend, not the proprietary formula."
def main() -> None:
    assert 1 <= len(LINE) <= 800
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
if __name__ == "__main__":
    main()

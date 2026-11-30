"""Generate the PIXORA logo set used for the PIXORA web UI.

Outputs SVGs into branding/out/. The wordmark is drawn with stroked paths instead
of text, so it renders identically everywhere (an <img> SVG cannot load web fonts).

Variants match @pixora/ui logoManager slots:
  icon            square mark                     (Logo variant="icon")
  inline-{theme}  mark + wordmark on one line     (Logo variant="inline")
  stacked-{theme} mark above wordmark             (Logo variant="stacked" / "stacked-futo")
"dark" files are used on the dark theme, so they carry light text.
"""
from pathlib import Path

OUT = Path(__file__).parent / "out"

GRAD_A, GRAD_B = "#4F46E5", "#06B6D4"   # indigo -> cyan
ACCENT = "#FFB020"                      # amber "pixel"
TEXT = {"dark": "#E6E9F5", "light": "#1E2246"}

ICON_BODY = f"""
  <defs>
    <linearGradient id="pxg" x1="0" y1="0" x2="1" y2="1">
      <stop offset="0" stop-color="{GRAD_A}"/>
      <stop offset="1" stop-color="{GRAD_B}"/>
    </linearGradient>
  </defs>
  <rect x="0" y="0" width="792" height="792" rx="176" fill="url(#pxg)"/>
  <path d="M290 580 V212 H420 A118 118 0 0 1 420 448 H290" fill="none" stroke="#FFFFFF"
        stroke-width="72" stroke-linecap="round" stroke-linejoin="round"/>
  <rect x="468" y="498" width="96" height="96" rx="22" fill="{ACCENT}"/>
"""

# Wordmark letters: cap height 140 (y 63..203), stroke 24. Each entry: (path, width).
LETTERS = {
    "P": ("M0 203 V63 H45 A37 37 0 0 1 45 137 H0", 82),
    "I": ("M0 63 V203", 0),
    "X": ("M0 63 L100 203 M100 63 L0 203", 100),
    "O": ("M65 63 A65 70 0 1 1 64.9 63 Z", 130),
    "R": ("M0 203 V63 H45 A37 37 0 0 1 45 137 H0 M40 137 L88 203", 88),
    "A": ("M0 203 L55 63 L110 203 M22 147 H88", 110),
}
GAP = 46
STROKE = 24


def wordmark(color: str) -> tuple[str, int]:
    """Return (svg group, total width) for PIXORA, origin at x=0."""
    parts, x = [], STROKE / 2
    for ch in "PIXORA":
        d, w = LETTERS[ch]
        parts.append(f'<path transform="translate({x:.1f} 0)" d="{d}"/>')
        x += w + GAP
    width = int(x - GAP + STROKE / 2)
    group = (f'<g fill="none" stroke="{color}" stroke-width="{STROKE}" '
             f'stroke-linecap="round" stroke-linejoin="round">{"".join(parts)}</g>')
    return group, width


def svg(viewbox: str, body: str) -> str:
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{viewbox}" '
            f'role="img" aria-label="PIXORA">{body}</svg>\n')


def main() -> None:
    OUT.mkdir(exist_ok=True)
    (OUT / "pixora-icon.svg").write_text(svg("0 0 792 792", ICON_BODY), encoding="utf-8")

    for theme, color in TEXT.items():
        wm, wm_w = wordmark(color)
        # inline: 266-high mark, then wordmark
        s = 266 / 792
        inline_w = 266 + 50 + wm_w
        body = f'<g transform="scale({s:.5f})">{ICON_BODY}</g><g transform="translate(316 0)">{wm}</g>'
        (OUT / f"pixora-inline-{theme}.svg").write_text(svg(f"0 0 {inline_w} 266", body), encoding="utf-8")

        # stacked: mark on top, wordmark scaled to 86% of width below
        mark = 440
        ms = mark / 792
        ws = (792 * 0.86) / wm_w
        wx = (792 - wm_w * ws) / 2
        body = (f'<g transform="translate({(792 - mark) / 2:.1f} 60) scale({ms:.5f})">{ICON_BODY}</g>'
                f'<g transform="translate({wx:.1f} {560 - 63 * ws:.1f}) scale({ws:.5f})">{wm}</g>')
        (OUT / f"pixora-stacked-{theme}.svg").write_text(svg("0 0 792 792", body), encoding="utf-8")

    print("wrote", sorted(p.name for p in OUT.glob("*.svg")))


if __name__ == "__main__":
    main()

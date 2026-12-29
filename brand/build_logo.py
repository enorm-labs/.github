"""Build the enorm-labs logo SVGs from Space Grotesk, matching artboard 1a."""
import json
import subprocess
import sys

from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont
from fontTools.varLib.instancer import instantiateVariableFont

FONT, OUT = sys.argv[1], sys.argv[2]
SIZE = 500
INK, PAPER, ACCENT, GREY = "#121212", "#F4F2EE", "#FF5A1F", "#9A9A94"

font = instantiateVariableFont(TTFont(FONT), {"wght": 700})
upem = font["head"].unitsPerEm
asc, desc = font["hhea"].ascent, -font["hhea"].descent
glyphs = font.getGlyphSet()


def shape(text):
    out = subprocess.run(
        ["hb-shape", f"--font-size={upem}", "--variations=wght=700", "--output-format=json", FONT, text],
        check=True, capture_output=True, text=True,
    ).stdout
    return json.loads(out)


def word(text, px, spacing_em):
    """Glyphs with x offsets in px, and the advance width as a browser counts it."""
    scale, x, items = px / upem, 0.0, []
    for g in shape(text):
        items.append((g["g"], x + g["dx"] * scale))
        x += g["ax"] * scale + spacing_em * px
    return items, x


def baseline(top, px, line_height):
    content = (asc + desc) * px / upem
    return top + (line_height - content) / 2 + asc * px / upem


def path(name, x, y, px):
    pen = SVGPathPen(glyphs)
    s = px / upem
    glyphs[name].draw(TransformPen(pen, (s, 0, 0, -s, x, y)))
    return pen.getCommands()


# Layout of artboard 1a: a column, items aligned to its end, centred in the square.
H1_PX, H1_LH, H1_LS = 144, 144 * 0.9, -0.065
LABS_PX, LABS_LH, LABS_LS, LABS_PAD, GAP = 34, 34, 0.02, 6, 4

enorm, enorm_w = word("enorm", H1_PX, H1_LS)
labs, labs_w = word("labs", LABS_PX, LABS_LS)
col_w = max(enorm_w, labs_w + LABS_PAD)
col_h = H1_LH + GAP + LABS_LH
left, top = (SIZE - col_w) / 2, (SIZE - col_h) / 2
right = left + col_w

h1_x, h1_y = right - enorm_w, baseline(top, H1_PX, H1_LH)
labs_x, labs_y = right - LABS_PAD - labs_w, baseline(top + H1_LH + GAP, LABS_PX, LABS_LH)


def fmt(v):
    return f"{v:.2f}".rstrip("0").rstrip(".")


def outlined():
    parts = []
    for i, (g, dx) in enumerate(enorm):
        fill = ACCENT if i == 0 else PAPER
        parts.append(f'<path fill="{fill}" d="{path(g, h1_x + dx, h1_y, H1_PX)}"/>')
    labs_d = "".join(path(g, labs_x + dx, labs_y, LABS_PX) for g, dx in labs)
    parts.append(f'<path fill="{GREY}" d="{labs_d}"/>')
    return "\n".join(parts)


def live_text():
    family = "font-family=\"'Space Grotesk', sans-serif\" font-weight=\"700\""
    return (
        f'<text x="{fmt(h1_x)}" y="{fmt(h1_y)}" {family} font-size="{H1_PX}" '
        f'letter-spacing="{fmt(H1_LS * H1_PX)}" fill="{PAPER}">'
        f'<tspan fill="{ACCENT}">e</tspan>norm</text>\n'
        f'<text x="{fmt(labs_x)}" y="{fmt(labs_y)}" {family} font-size="{LABS_PX}" '
        f'letter-spacing="{fmt(LABS_LS * LABS_PX)}" fill="{GREY}">labs</text>'
    )


def svg(body, title):
    return (
        f'<svg xmlns="http://www.w3.org/2000/svg" width="{SIZE}" height="{SIZE}" '
        f'viewBox="0 0 {SIZE} {SIZE}" role="img" aria-label="enorm labs">\n'
        f"<title>{title}</title>\n"
        f'<rect width="{SIZE}" height="{SIZE}" fill="{INK}"/>\n{body}\n</svg>\n'
    )


with open(f"{OUT}/enorm-labs-logo.svg", "w") as f:
    f.write(svg(outlined(), "enorm labs"))
with open(f"{OUT}/enorm-labs-logo-source.svg", "w") as f:
    f.write(svg(live_text(), "enorm labs (editable text, needs Space Grotesk Bold)"))
print(f"enorm {enorm_w:.1f}px wide at x={h1_x:.1f}, baseline {h1_y:.1f}; labs at x={labs_x:.1f}, baseline {labs_y:.1f}")

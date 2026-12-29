# enorm-labs logo

![enorm labs](enorm-labs-logo.png)

"enorm" is short for _enormous_, and holds _Norman_: the orange **e** sets off **norm**.

| File                         | Use                                                                         |
| ---------------------------- | --------------------------------------------------------------------------- |
| `enorm-labs-logo.png`        | The GitHub org avatar, 500 × 500                                            |
| `enorm-labs-logo@2x.png`     | The same at 1000 × 1000                                                     |
| `enorm-labs-logo.svg`        | Letters as outlines: renders the same everywhere, no font needed            |
| `enorm-labs-logo-source.svg` | Live text, to edit in Figma, Inkscape or Illustrator; needs the font below  |
| `build_logo.py`              | Builds both SVGs from the font; the layout numbers sit at the top           |
| `fonts/`                     | Space Grotesk (variable), SIL Open Font License 1.1 (`fonts/OFL.txt`)       |

## Type

- **Space Grotesk Bold** (weight 700), by Florian Karsten. Free under the SIL OFL 1.1, on [Google Fonts](https://fonts.google.com/specimen/Space+Grotesk).
- `enorm`: 144 px on the 500 px square, letter spacing −0.065 em.
- `labs`: 34 px, letter spacing 0.02 em, right-aligned under `enorm`.

## Colours

| Name   | Hex       | Used for                |
| ------ | --------- | ----------------------- |
| Ink    | `#121212` | Background              |
| Paper  | `#F4F2EE` | `norm`                  |
| Signal | `#FF5A1F` | The `e`                 |
| Grey   | `#9A9A94` | `labs`                  |

## Rebuild

Needs Python with `fonttools`, and HarfBuzz's `hb-shape` (`brew install harfbuzz`) and `rsvg-convert` (`brew install librsvg`).

```sh
python3 -m venv .venv && .venv/bin/pip install fonttools
.venv/bin/python build_logo.py "fonts/SpaceGrotesk[wght].ttf" .
rsvg-convert -w 500 -h 500 enorm-labs-logo.svg -o enorm-labs-logo.png
rsvg-convert -w 1000 -h 1000 enorm-labs-logo.svg -o enorm-labs-logo@2x.png
```

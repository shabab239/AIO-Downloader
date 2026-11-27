"""Builds the AIO Downloader brand: SVG sources in assets/brand/ and the PNG/ICO renders.

    python assets/brand/_build/build_brand.py            # SVGs + PNGs (needs Playwright + Pillow)
    python assets/brand/_build/build_brand.py --svg-only

The mark: three download streams that merge into one arrow ("all in one").
Look: flat and minimal. One indigo (#5e6ad2, the default accent in app/src/design/tokens.css),
a white mark, no gradients or glows.
After a change, regenerate the app icons with
    npx --prefix app tauri icon assets/brand/png/app-icon-1024.png -o <tmp>
and copy 32x32/64x64/128x128/128x128@2x/icon.png/icon.ico/icon.icns into app/src-tauri/icons/.
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
BRAND = os.path.dirname(HERE)
ROOT = os.path.dirname(os.path.dirname(BRAND))

# ---- geometry (64 x 64 grid) -------------------------------------------------
SIDE_L = "M19 10.5C19 22.5 32 21 32 31.5"
SIDE_R = "M45 10.5C45 22.5 32 21 32 31.5"
STEM = "M32 10.5V44"
HEAD = "M22.5 35L32 44.5 41.5 35"
BASE = "M17 53H47"


def glyph(color="#fff", side_opacity=0.62, width=5.2, base=True):
    side = f'stroke="{color}" stroke-opacity="{side_opacity}"'
    main = f'stroke="{color}"'
    out = [
        f'<g fill="none" stroke-width="{width}" stroke-linecap="round" stroke-linejoin="round">',
        f'<path d="{SIDE_L}" {side}/>',
        f'<path d="{SIDE_R}" {side}/>',
        f'<path d="{STEM}" {main}/>',
        f'<path d="{HEAD}" {main}/>',
    ]
    if base:
        out.append(f'<path d="{BASE}" {main}/>')
    out.append("</g>")
    return "".join(out)


def app_icon(size=1024, full=False):
    """Flat indigo rounded tile with the white mark. full=True fills the canvas (small sizes / ICO)."""
    pad = 0 if full else 72
    s = 64
    k = (size - 2 * pad) / s
    r = 14.5 if not full else 13
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 {size} {size}">
<g transform="translate({pad} {pad}) scale({k})">
<rect width="64" height="64" rx="{r}" fill="#5e6ad2"/>
{glyph(side_opacity=0.6)}
</g>
</svg>'''


def mark(color="#5e6ad2", size=64):
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 64 64">{glyph(color, side_opacity=0.55)}</svg>'


def tray(color, active=False, size=32, dot="#7f89e8"):
    """Tray glyph: bolder strokes, no faded sides (they vanish at 16 px)."""
    accent = f'<circle cx="52" cy="13" r="8.5" fill="{dot}" stroke="#0b0c0e" stroke-width="3"/>' if active else ""
    return f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}" viewBox="0 0 64 64">{glyph(color, side_opacity=0.7, width=6.4)}{accent}</svg>'


def wordmark(text_color):
    return f'''<svg xmlns="http://www.w3.org/2000/svg" width="420" height="96" viewBox="0 0 420 96">
<g transform="translate(8 16)">{app_icon_inline()}</g>
<text x="92" y="61" font-family="Inter, 'Segoe UI', sans-serif" font-size="40" font-weight="650" letter-spacing="-1" fill="{text_color}">AIO <tspan font-weight="450">Downloader</tspan></text>
</svg>'''


def app_icon_inline():
    inner = app_icon(64, full=True)
    return inner.split(">", 1)[1].rsplit("</svg>", 1)[0]


SVGS = {
    "app-icon.svg": app_icon(1024),
    "app-icon-small.svg": app_icon(64, full=True),
    "logo-mark.svg": mark("#5e6ad2"),
    "logo-mark-on-dark.svg": mark("#ffffff"),
    "logo-mark-mono.svg": mark("#000000"),
    "logo-wordmark-dark.svg": wordmark("#ededef"),
    "logo-wordmark-light.svg": wordmark("#18181b"),
    "tray/tray-idle.svg": tray("#ffffff"),
    "tray/tray-downloading.svg": tray("#ffffff", True),
    "tray/tray-idle-light.svg": tray("#18181b"),
    "tray/tray-downloading-light.svg": tray("#18181b", True, dot="#5e6ad2"),
    "tray/tray-idle-template.svg": tray("#000000", size=64),
    "tray/tray-downloading-template.svg": tray("#000000", True, size=64, dot="#000000"),
}

# name -> (svg, px)
PNGS = {
    "png/app-icon-1024.png": ("app-icon.svg", 1024),
    "png/app-icon-512.png": ("app-icon.svg", 512),
    "png/app-icon-256.png": ("app-icon.svg", 256),
    "png/app-icon-128.png": ("app-icon.svg", 128),
    "png/app-icon-48.png": ("app-icon-small.svg", 48),
    "png/app-icon-32.png": ("app-icon-small.svg", 32),
    "png/app-icon-16.png": ("app-icon-small.svg", 16),
    "png/logo-wordmark-dark@2x.png": ("logo-wordmark-dark.svg", 840),
    "png/logo-wordmark-light@2x.png": ("logo-wordmark-light.svg", 840),
}
TRAY_PNGS = {
    "tray-idle.png": ("tray/tray-idle.svg", 32),
    "tray-downloading.png": ("tray/tray-downloading.svg", 32),
    "tray-idle-light.png": ("tray/tray-idle-light.svg", 32),
    "tray-downloading-light.png": ("tray/tray-downloading-light.svg", 32),
    "tray-idle-template.png": ("tray/tray-idle-template.svg", 64),
    "tray-downloading-template.png": ("tray/tray-downloading-template.svg", 64),
}
EXT_PNGS = {
    "icon-16.png": ("app-icon-small.svg", 16),
    "icon-32.png": ("app-icon-small.svg", 32),
    "icon-48.png": ("app-icon-small.svg", 48),
    "icon-128.png": ("app-icon.svg", 128),
}


def write_svgs():
    for name, svg in SVGS.items():
        p = os.path.join(BRAND, name)
        os.makedirs(os.path.dirname(p), exist_ok=True)
        with open(p, "w", encoding="utf-8", newline="\n") as f:
            f.write(svg + "\n")


def render(jobs):
    from playwright.sync_api import sync_playwright

    with sync_playwright() as pw:
        try:
            b = pw.chromium.launch()
        except Exception:  # no bundled Chromium: use the installed Edge
            b = pw.chromium.launch(channel="msedge")
        pg = b.new_page()
        for out, (svg_name, px) in jobs.items():
            svg = open(os.path.join(BRAND, svg_name), encoding="utf-8").read()
            w = px
            h = px
            if "wordmark" in svg_name:
                h = round(px * 96 / 420)
            pg.set_viewport_size({"width": w, "height": h})
            html = f'<html><body style="margin:0;background:transparent">{svg.replace("<svg ", f"<svg style=\"display:block;width:{w}px;height:{h}px\" ", 1)}</body></html>'
            pg.set_content(html)
            os.makedirs(os.path.dirname(out), exist_ok=True)
            pg.screenshot(path=out, omit_background=True, clip={"x": 0, "y": 0, "width": w, "height": h})
        b.close()


def main():
    write_svgs()
    if "--svg-only" in sys.argv:
        return
    render({os.path.join(BRAND, k): v for k, v in PNGS.items()})
    render({os.path.join(ROOT, "app", "src-tauri", "icons", "tray", k): v for k, v in TRAY_PNGS.items()})
    render({os.path.join(ROOT, "extension", "static", "icons", k): v for k, v in EXT_PNGS.items()})
    from PIL import Image

    ico = Image.open(os.path.join(BRAND, "png", "app-icon-256.png"))
    ico.save(os.path.join(BRAND, "app-icon.ico"), sizes=[(16, 16), (24, 24), (32, 32), (48, 48), (64, 64), (128, 128), (256, 256)])
    print("brand built")


if __name__ == "__main__":
    main()

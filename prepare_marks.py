"""Use the original artwork as an alpha mask. No redrawing or system fonts."""
from base64 import b64encode
from pathlib import Path

root = Path(__file__).resolve().parent
logo = b64encode((root / "brand/indsro-logo.png").read_bytes()).decode()
for variant, color in [('white', '#fff'), ('black', '#010101'), ('icon', '#fff')]:
    icon = variant == 'icon'
    view = '0 -36 212 212' if icon else '0 0 595 137'
    w,h = (212,212) if icon else (595,137)
    bg = '<rect x="0" y="-36" width="212" height="212" fill="#010101"/>' if icon else ''
    svg = f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}" width="{w}" height="{h}">
<title>INDSRO</title>
<defs><mask id="shape" style="mask-type:alpha" maskUnits="userSpaceOnUse" x="0" y="0" width="595" height="137">
<image href="data:image/png;base64,{logo}" width="595" height="137"/>
</mask></defs>{bg}
<rect width="595" height="137" fill="{color}" mask="url(#shape)"/>
</svg>'''
    out = 'favicon' if icon else 'logo-' + variant
    target = 'brand' if variant == 'black' else 'dist/assets'
    (root / target / (out+'.svg')).write_text(svg, encoding='utf-8')

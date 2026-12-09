"""Streeka App Store creative assets (Header / Search Results), iOS 27+.

Search Results: 3:2, min 1920x1280, max 3840x2560, jpg/png, no alpha.
  Safe area on the 3840x2560 template: 2168x1030 at x836 y765.
Product page Header: 21:9, 3840x1646, png only, no alpha.
  Safe area: 1646x661 at x1097 y493.
Key text and the rider's face must sit inside the safe area.

Run: python3 build_creative.py [--test-one] [outdir]   (needs Google Chrome + ImageMagick; fonts from ~/Library/Fonts)
Writes each variant plus a *-safe copy with the safe area drawn on it (for checking only).
"""
import os, subprocess, sys

PHOTO = os.path.expanduser('~/Desktop/appstore options/20261018_020224321_iOS-clean.jpg')  # 3504x2336, Sam, Oct 2026, race number removed
FONTS = os.path.expanduser('~/Library/Fonts')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TEST_ONE_ONLY = '--test-one' in sys.argv
ARGS = [a for a in sys.argv[1:] if a != '--test-one']
OUT = ARGS[0] if ARGS else os.path.join(os.path.dirname(os.path.abspath(__file__)), '.render', 'creative')

K = 3504 / 3840
FORMATS = {
    # canvas, safe (x,y,w,h), photo css (size / position), hero font px, scrim centre, output ext
    'search': dict(W=3504, H=2336, SAFE=(836*K, 765*K, 2168*K, 1030*K),
                   bg='center/cover', font=236, scrim='30% 50%', ext='jpg'),
    # photo scaled to 3840 wide (x1.096), shifted up so the head clears the safe-area top
    'header': dict(W=3840, H=1646, SAFE=(1097, 493, 1646, 661),
                   bg='0 -138px/3840px auto', font=184, scrim='37% 50%', ext='png'),
}

LIME, CREAM = '#D8F55A', '#F5EFE6'
KNOW = 'KNOW<br>WHERE<br>YOU<br>STAND'
VARIANTS = {  # name: (format, hero html, colour, scrim strength)
    'search-know-white':  ('search', KNOW, CREAM, .55),
    'search-know-lime':   ('search', KNOW, LIME, .70),
    'search-bends-white': ('search', 'A PLAN<br>THAT<br>BENDS', CREAM, .55),
    'header-know-lime':   ('header', KNOW, LIME, .70),
}

# PPO Test One, 9 Dec 2026: B = adaptability, C = coach answering. Same photo as A so only the message changes.
ADAPTS = f'<span style="font-size:.86em">LIFE<br>HAPPENS.<br><span style="color:{LIME}">YOUR PLAN<br>ADAPTS.</span></span>'  # .86em so YOUR PLAN clears the rider's arm
def bubble(text, bg, side):
    r = '.35em .35em .08em .35em' if side == 'r' else '.35em .35em .35em .08em'
    return (f'<div style="display:table;background:{bg};color:#14161C;border-radius:{r};'
            f'padding:.16em .34em .1em;margin:{"0 0 .22em auto" if side == "r" else "0"}">{text}</div>')
ONTRACK = (f'<div style="font-size:.5em;line-height:1">'
           f'{bubble("AM I ON TRACK?", CREAM, "r")}{bubble("YES. HERE&rsquo;S WHY.", LIME, "l")}</div>')
TEST_ONE = {
    'header-B-adapts':  ('header', ADAPTS, CREAM, .70),
    'search-B-adapts':  ('search', ADAPTS, CREAM, .70),
    'header-C-ontrack': ('header', ONTRACK, CREAM, .55),
    'search-C-ontrack': ('search', ONTRACK, CREAM, .55),
}
if TEST_ONE_ONLY:
    VARIANTS = TEST_ONE

def page(f, hero, colour, scrim, show_safe):
    W, H, (sx, sy, sw, sh) = f['W'], f['H'], f['SAFE']
    safe = (f'<div style="position:absolute;left:{sx}px;top:{sy}px;width:{sw}px;height:{sh}px;'
            f'outline:8px dashed #ff2d55"></div>') if show_safe else ''
    return f'''<!doctype html><html><head><style>
@font-face{{font-family:Barlow;src:url("file://{FONTS}/BarlowCondensed-Black.ttf")}}
html,body{{margin:0;width:{W}px;height:{H}px;overflow:hidden}}
body{{background:url("file://{PHOTO}") {f['bg']} no-repeat;position:relative}}
.scrim{{position:absolute;inset:0;background:radial-gradient(42% 55% at {f['scrim']},rgba(20,22,28,{scrim*.8}) 0%,
  rgba(20,22,28,{scrim*.45}) 55%,rgba(20,22,28,0) 100%)}}
h1{{position:absolute;left:{sx + 40}px;top:{sy}px;height:{sh}px;margin:0;display:flex;align-items:center;
  font-family:Barlow;font-size:{f['font']}px;line-height:.86;letter-spacing:-2px;color:{colour}}}
</style></head><body><div class="scrim"></div><h1><span>{hero}</span></h1>{safe}</body></html>'''

def render(name, f, html):
    src = os.path.join(OUT, f'{name}.html')
    with open(src, 'w') as fh:
        fh.write(html)
    shot = os.path.join(OUT, f'{name}.shot.png')
    subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                    '--allow-file-access-from-files', '--force-device-scale-factor=1',
                    f'--window-size={f["W"]},{f["H"]}', f'--screenshot={shot}', f'file://{src}'],
                   check=True, capture_output=True)
    out = os.path.join(OUT, f'{name}.{f["ext"]}')
    # flatten: Apple rejects alpha channels
    subprocess.run(['magick', shot, '-background', 'black', '-alpha', 'remove', '-alpha', 'off',
                    '-quality', '92', out], check=True, capture_output=True)
    os.remove(shot)
    os.remove(src)
    return out

if __name__ == '__main__':
    os.makedirs(OUT, exist_ok=True)
    for name, (fmt, hero, colour, scrim) in VARIANTS.items():
        f = FORMATS[fmt]
        render(name, f, page(f, hero, colour, scrim, False))
        render(name + '-safe', f, page(f, hero, colour, scrim, True))
    print(OUT)

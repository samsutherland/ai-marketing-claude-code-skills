"""Streeka App Store screenshots: frameless, 6.9" (1320x2868).

Source screens (status bar already cropped off) live in OneDrive:
  .../Launch Screenshots/v1.1/v1_1 Screenshots/AppStore/In-cropped/
Output goes to .../AppStore/Out-<date>/.

Type: reel big-words system (Barlow Condensed Black hero, Atkinson Hyperlegible
Bold lowercase support, left aligned). Hero in brand lime on charcoal.

Run: python3 build.py   (needs Google Chrome; fonts from ~/Library/Fonts)
Edit SLOTS to change order or captions.
"""
import html, os, subprocess, datetime

APPSTORE = os.path.expanduser(
    '~/Library/CloudStorage/OneDrive-Personal/SSSH/streeka/Sales and Marketing/'
    'Launch Screenshots/v1.1/v1_1 Screenshots/AppStore')
SRC = f'{APPSTORE}/In-cropped'
OUT = f'{APPSTORE}/Out-{datetime.date.today().isoformat()}'
FONTS = os.path.expanduser('~/Library/Fonts')
CHROME = '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome'
TMP = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.render')

SLOTS = [  # (screen file, hero (use <br> for line break), support line)
    ('chat-ontrack.png','KNOW WHERE<br>YOU STAND',  'ask sami if you’re on track. it has read every ride.'),
    ('plan.png',        'A PLAN THAT<br>BENDS',     'miss a session and your week adjusts around real life.'),
    ('session.png',     'KNOW WHAT<br>TO DO',       'every session spelled out: warm-up, main set, cool-down.'),
    ('power.png',       'SEE IT<br>WORKING',        '+11 w in 41 days. proof, not guesswork.'),
    ('dna.png',         'WHAT EACH<br>RIDE BUILT',  'ride dna shows what a session trained, not just how far.'),
    ('chat2.png',       'STRAIGHT<br>ANSWERS',      'what to change, and why you’re closer than you think.'),
    ('ride-stats.png',  'EVERY RIDE,<br>DECODED',   'power, heart rate and efficiency at a glance.'),
    ('key-efforts.png', 'FIND YOUR<br>STRENGTHS',   'your sprints and climbs, ranked for you.'),
    ('fitness.png',     'FRESH ON<br>RACE DAY',     'watch fitness build and fatigue come down.'),
]

CSS = f'''
@font-face{{font-family:Barlow;src:url("file://{FONTS}/BarlowCondensed-Black.ttf")}}
@font-face{{font-family:Atk;src:url("file://{FONTS}/AtkinsonHyperlegible-Bold.ttf")}}
html,body{{margin:0;width:1320px;height:2868px;overflow:hidden}}
body{{background:radial-gradient(120% 70% at 20% 0%,#3a3e4d 0%,#2a2d38 55%,#23252f 100%);position:relative}}
.cap{{position:absolute;left:110px;right:110px;top:190px}}
h1{{font-family:Barlow;font-size:190px;line-height:.86;letter-spacing:-3px;color:#D8F55A;margin:0}}
p{{font-family:Atk;font-size:58px;line-height:1.2;color:#F5EFE6;margin:44px 0 0;max-width:1000px}}
.shot{{position:absolute;left:110px;top:800px;width:1100px;height:2300px;border-radius:72px;overflow:hidden;
 box-shadow:0 40px 120px rgba(0,0,0,.55);border:3px solid rgba(255,255,255,.08);background:#2a2d38}}
.shot img{{width:1100px;display:block}}
'''

# iPad 13" (2064x2752). Screens cropped from the iPad captures in v1.1 App Store/iPad.
IPAD_SRC = f'{APPSTORE}/In-cropped-ipad'
IPAD_OUT = f'{OUT}-ipad'
IPAD_SLOTS = [
    ('chat.png',           'KNOW WHERE<br>YOU STAND', 'ask sami if you’re on track. it has read every ride.'),
    ('plan.png',           'A PLAN THAT<br>BENDS',    'miss a session and your week adjusts around real life.'),
    ('session.png',        'KNOW WHAT<br>TO DO',      'every session spelled out: warm-up, main set, cool-down.'),
    ('insights-power.png', 'SEE IT<br>WORKING',       'power, efficiency and your riding style, tracked over time.'),
    ('ride-stats.png',     'EVERY RIDE,<br>DECODED',  'power, heart rate and your best efforts at a glance.'),
    ('fitness.png',        'FRESH ON<br>RACE DAY',    'watch fitness build and fatigue come down.'),
]
IPAD_CSS = CSS.replace('width:1320px;height:2868px', 'width:2064px;height:2752px') \
    .replace('left:110px;right:110px;top:190px', 'left:170px;right:170px;top:200px') \
    .replace('font-size:190px', 'font-size:250px').replace('letter-spacing:-3px', 'letter-spacing:-4px') \
    .replace('font-size:58px', 'font-size:78px').replace('margin:44px 0 0;max-width:1000px', 'margin:52px 0 0;max-width:1700px') \
    .replace('left:110px;top:800px;width:1100px;height:2300px;border-radius:72px', 'left:170px;top:900px;width:1724px;height:2400px;border-radius:64px') \
    .replace('.shot img{width:1100px', '.shot img{width:1724px')


def render(slots, src, out, css, size):
    os.makedirs(out, exist_ok=True); os.makedirs(TMP, exist_ok=True)
    for i, (img, hero, sub) in enumerate(slots, 1):
        doc = (f'<!doctype html><html><head><meta charset=utf-8><style>{css}</style></head><body>'
               f'<div class=cap><h1>{hero}</h1><p>{html.escape(sub)}</p></div>'
               f'<div class=shot><img src="file://{src}/{img}"></div></body></html>')
        page = f'{TMP}/slot{i}.html'
        open(page, 'w').write(doc)
        subprocess.run([CHROME, '--headless=new', '--disable-gpu', '--hide-scrollbars',
                        '--force-device-scale-factor=1', '--allow-file-access-from-files',
                        '--virtual-time-budget=2000', f'--window-size={size}',
                        f'--screenshot={out}/{i:02d}.png', f'file://{page}'], capture_output=True)
        print(f'{out}/{i:02d}.png')


if __name__ == '__main__':
    import sys
    which = sys.argv[1] if len(sys.argv) > 1 else 'all'   # iphone | ipad | all
    if which in ('iphone', 'all'):
        render(SLOTS, SRC, OUT, CSS, '1320,2868')
        # App Store Connect's "iPhone with Dynamic Island (medium display)" slot
        # (6.1"/6.3") only accepts 1206x2622. Same aspect ratio to 0.07%, so downscale.
        out63 = f'{OUT}-6.3in'
        os.makedirs(out63, exist_ok=True)
        for i in range(1, len(SLOTS) + 1):
            subprocess.run(['sips', '-z', '2622', '1206', f'{OUT}/{i:02d}.png',
                            '--out', f'{out63}/{i:02d}.png'], capture_output=True)
        print(out63)
        # "iPhone with Face ID (large display)" slot (6.5") takes 1284x2778. Its aspect is
        # 0.4% wider, so scale to 1284 wide (-> 2790 tall) and trim 12px off the bottom,
        # where the phone screen already runs off the canvas. Flatten: Apple rejects alpha.
        out65 = f'{OUT}-6.5in'
        os.makedirs(out65, exist_ok=True)
        for i in range(1, len(SLOTS) + 1):
            subprocess.run(['magick', f'{OUT}/{i:02d}.png', '-resize', '1284x', '-gravity', 'north',
                            '-crop', '1284x2778+0+0', '+repage', '-background', 'black',
                            '-alpha', 'remove', '-alpha', 'off', f'{out65}/{i:02d}.png'], capture_output=True)
        print(out65)
    if which in ('ipad', 'all'):
        render(IPAD_SLOTS, IPAD_SRC, IPAD_OUT, IPAD_CSS, '2064,2752')

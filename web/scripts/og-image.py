"""zaneliu.me 的封面图（public/og.png）。用法：uvx --with resvg-py python scripts/og-image.py <随机种子> <输出路径>；字体要先把 @fontsource/instrument-serif 的 woff2 转成 ttf 放到 /tmp/ogcard/。
（og:image / 搜索结果缩略图）：1200x630，和网站同一套配色、字体、梅枝背景。"""
import math, random, sys
import resvg_py

W, H = 1200, 630
BG, FG, MUTED, FAINT, ACCENT = '#faf9f6', '#1d1c1a', '#75736d', '#a9a69e', '#c2410c'
rnd = random.Random(int(sys.argv[1]) if len(sys.argv) > 1 else 7)

# 梅枝：和网站背景同一套生长规则（从四条边长出来，前 30 步多分叉，之后临界生长）
lines = []
def grow(seeds):
    steps = list(seeds)
    while steps and len(lines) < 9000:
        nxt = []
        for x, y, rad, c in steps:
            c[0] += 1
            l = rnd.random() * 9
            nx, ny = x + l * math.cos(rad), y + l * math.sin(rad)
            lines.append((x, y, nx, ny))
            if nx < -60 or nx > W + 60 or ny < -60 or ny > H + 60:
                continue
            rate = 0.8 if c[0] <= 30 else 0.5
            if rnd.random() < rate:
                nxt.append((nx, ny, rad + rnd.random() * math.pi / 12, c))
            if rnd.random() < rate:
                nxt.append((nx, ny, rad - rnd.random() * math.pi / 12, c))
        steps = nxt
grow([
    (rnd.random() * W, 0, math.pi / 2, [0]),
    (rnd.random() * W, H, -math.pi / 2, [0]),
    (0, rnd.random() * H, 0, [0]),
    (W, rnd.random() * H, math.pi, [0]),
])
path = ''.join(f'M{a:.1f} {b:.1f}L{c:.1f} {d:.1f}' for a, b, c, d in lines)

svg = f'''<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 {W} {H}">
  <defs>
    <radialGradient id="fade" cx="50%" cy="50%" r="62%">
      <stop offset="0.35" stop-color="#fff" stop-opacity="0"/>
      <stop offset="1" stop-color="#fff" stop-opacity="1"/>
    </radialGradient>
    <mask id="m"><rect width="{W}" height="{H}" fill="url(#fade)"/></mask>
  </defs>
  <rect width="{W}" height="{H}" fill="{BG}"/>
  <path d="{path}" stroke="{FG}" stroke-opacity="0.16" stroke-width="1.1" fill="none" mask="url(#m)"/>
  <text x="{W/2}" y="318" text-anchor="middle" font-family="Instrument Serif" font-size="168" fill="{FG}" letter-spacing="-2"><tspan font-style="italic" fill="{ACCENT}">Zane</tspan> Liu</text>
  <text x="{W/2}" y="392" text-anchor="middle" font-family="Helvetica Neue" font-size="30" fill="{MUTED}">Software engineer · Beijing</text>
  <rect x="{W/2 - 28}" y="438" width="56" height="2" rx="1" fill="{ACCENT}" fill-opacity="0.7"/>
  <text x="{W/2}" y="500" text-anchor="middle" font-family="Helvetica Neue" font-size="24" fill="{FAINT}" letter-spacing="3">zaneliu.me</text>
</svg>'''
out = sys.argv[2] if len(sys.argv) > 2 else '/tmp/ogcard/og.png'
png = resvg_py.svg_to_bytes(
    svg_string=svg,
    font_files=['/tmp/ogcard/instrument-serif-latin-400-normal.ttf', '/tmp/ogcard/instrument-serif-latin-400-italic.ttf'],
)
open(out, 'wb').write(bytes(png))
print(out, len(lines), 'segments')

#!/usr/bin/env python3
"""Deterministic, dependency-free SVG artwork for the profile."""
from math import sin, cos, pi
from pathlib import Path
P=Path(__file__).resolve().parents[2]/'assets/portfolio'; P.mkdir(parents=True,exist_ok=True)
def path(points): return ' '.join(('M' if i==0 else 'L')+f'{x:.2f},{y:.2f}' for i,(x,y) in enumerate(points))
def hero(kind,theme):
 dark=theme=='dark'; bg='#0c0d0f' if dark else '#fafafb'; ink='#edeef1' if dark else '#121417'; muted='#83888f' if dark else '#676c74'; line='#8c949e' if dark else '#737b86'
 s=[f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="470" viewBox="0 0 1200 470"><rect width="1200" height="470" fill="{bg}"/><path d="M52 56H1148 M52 414H1148" stroke="{line}" opacity=".45"/><text x="52" y="39" fill="{muted}" font-family="monospace" font-size="13" letter-spacing="3">JOSHUA DE FREITAS / PORTFOLIO</text><text x="1148" y="39" text-anchor="end" fill="{muted}" font-family="monospace" font-size="13" letter-spacing="2">FORM · SYSTEM · SIGNAL</text>']
 if kind=='field':
  for j in range(41):
   pts=[]
   for i in range(181):
    x=i/180*2-1; y=(j-20)/20
    px=600+450*x; py=235+125*y+46*sin(5*x+2*y)*cos(2*y)*(.5+.5*cos(pi*x/2))
    pts.append((px,py))
   s.append(f'<path d="{path(pts)}" fill="none" stroke="{ink}" stroke-width=".8" opacity="{.20+.40*(1-abs(j-20)/21):.2f}"/>')
 elif kind=='orbit':
  for j in range(50):
   a=pi*j/50; pts=[]
   for i in range(241):
    t=2*pi*i/240; r=1+.22*cos(3*t+2*a); x=350*r*cos(t); y=120*r*sin(t); pts.append((600+x*cos(a)-y*sin(a)*.5,235+x*sin(a)*.42+y*cos(a)))
   s.append(f'<path d="{path(pts)}" fill="none" stroke="{ink}" stroke-width=".7" opacity=".32"/>')
 else:
  for j in range(38):
   u=2*pi*j/38; pts=[]
   for i in range(241):
    v=2*pi*i/240; x=(2+.65*cos(v))*cos(u); y=(2+.65*cos(v))*sin(u); z=.65*sin(v)+.23*sin(3*u); pts.append((600+155*x+48*y,235+45*y-95*z))
   s.append(f'<path d="{path(pts)}" fill="none" stroke="{ink}" stroke-width=".8" opacity=".46"/>')
 s.append(f'<text x="52" y="441" fill="{muted}" font-family="monospace" font-size="12" letter-spacing="2">COMPUTATIONAL STUDY / {kind.upper()}</text><text x="1148" y="441" text-anchor="end" fill="{muted}" font-family="monospace" font-size="12" letter-spacing="2">INDEPENDENT OF SCALE</text></svg>'); (P/f'hero-{kind}-{theme}.svg').write_text(''.join(s))
for k in ('field','orbit','surface'):
 for t in ('light','dark'): hero(k,t)
icons={'data':'<ellipse cx="32" cy="15" rx="19" ry="7"/><path d="M13 15v20c0 4 9 7 19 7s19-3 19-7V15 M13 25c0 4 9 7 19 7s19-3 19-7"/>','ai':'<circle cx="32" cy="32" r="21"/><path d="M17 25l15-11 15 11-5 19H22z M17 25l15 7 15-7 M32 14v18l10 12 M32 32L22 44"/>','science':'<ellipse cx="32" cy="32" rx="25" ry="10"/><ellipse cx="32" cy="32" rx="25" ry="10" transform="rotate(60 32 32)"/><ellipse cx="32" cy="32" rx="25" ry="10" transform="rotate(120 32 32)"/><circle cx="32" cy="32" r="2"/>','systems':'<rect x="12" y="12" width="40" height="40" rx="3"/><path d="M19 24l8 8-8 8 M32 40h13 M23 6v6 M41 6v6 M23 52v6 M41 52v6"/>','economics':'<circle cx="14" cy="43" r="4"/><circle cx="31" cy="19" r="4"/><circle cx="50" cy="36" r="4"/><path d="M17 40l12-18 M35 21l12 12 M18 43l28-6 M8 54h48"/>','design':'<circle cx="32" cy="32" r="23"/><rect x="16" y="16" width="32" height="32"/><path d="M9 32h46 M32 9v46 M16 16l32 32 M48 16L16 48"/>'}
for name,body in icons.items():
 for theme in ('light','dark'):
  color='#424850' if theme=='light' else '#c6cbd2'
  (P/f'icon-{name}-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64" width="64" height="64"><g fill="none" stroke="{color}" stroke-width="1.3" stroke-linecap="round" stroke-linejoin="round">{body}</g></svg>')
# A two-centre network for the Sekiya interlude.
for theme in ('light','dark'):
 dark=theme=='dark'; bg='#15171a' if dark else '#f0f1f3'; ink='#d8dce1' if dark else '#30353b'
 lines=[]
 for a in range(15):
  t=2*pi*a/15; x=420+150*cos(t); y=120+65*sin(t); xx=780+150*cos(t+.7); yy=120+65*sin(t+.7)
  lines.append(f'<path d="M{x:.1f} {y:.1f} Q600 {120+90*sin(2*t):.1f} {xx:.1f} {yy:.1f}"/>')
 (P/f'sekiya-{theme}.svg').write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="1200" height="240" viewBox="0 0 1200 240"><rect width="1200" height="240" fill="{bg}"/><g fill="none" stroke="{ink}" stroke-width=".8" opacity=".45">'+''.join(lines)+f'<ellipse cx="420" cy="120" rx="150" ry="65"/><ellipse cx="780" cy="120" rx="150" ry="65"/></g><circle cx="420" cy="120" r="3" fill="{ink}"/><circle cx="780" cy="120" r="3" fill="{ink}"/></svg>')

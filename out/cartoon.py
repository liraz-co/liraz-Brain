def head(skin,hairc,hair_back,fringe,extra_eyes='',ears=True,mouth='grin',brow=-6):
    return f'''
{hair_back}
<ellipse cx="55" cy="165" rx="16" ry="22" fill="{skin}"/><ellipse cx="245" cy="165" rx="16" ry="22" fill="{skin}"/>
<ellipse cx="150" cy="150" rx="98" ry="108" fill="{skin}" stroke="#2d2a3e" stroke-width="5"/>
{fringe}
<ellipse cx="105" cy="150" rx="26" ry="30" fill="#fff" stroke="#2d2a3e" stroke-width="4"/>
<ellipse cx="195" cy="150" rx="26" ry="30" fill="#fff" stroke="#2d2a3e" stroke-width="4"/>
<circle cx="112" cy="155" r="11" fill="#2d2a3e"/><circle cx="188" cy="155" r="11" fill="#2d2a3e"/>
<circle cx="116" cy="150" r="4" fill="#fff"/><circle cx="192" cy="150" r="4" fill="#fff"/>
<path d="M72 {112+brow} q32 -24 62 0" stroke="#2d2a3e" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M166 {112+brow} q32 -24 62 0" stroke="#2d2a3e" stroke-width="9" fill="none" stroke-linecap="round"/>
<path d="M143 178 q7 22 -2 26 q10 6 20 0" stroke="#2d2a3e" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>
<path d="M82 212 q68 70 136 0 q-68 -18 -136 0z" fill="#8b1a3a" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/>
<path d="M92 213 q58 -12 116 0 l-4 14 q-54 -10 -108 0z" fill="#fff"/>
<ellipse cx="85" cy="205" rx="17" ry="10" fill="#f9a8b8" opacity=".6"/><ellipse cx="215" cy="205" rx="17" ry="10" fill="#f9a8b8" opacity=".6"/>
{extra_eyes}'''

def hardhat(c):
    return f'''<path d="M48 78 q102 -110 204 0z" fill="{c}" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/>
<rect x="30" y="74" width="240" height="20" rx="10" fill="{c}" stroke="#2d2a3e" stroke-width="5"/>
<rect x="136" y="22" width="28" height="56" rx="8" fill="#fff" opacity=".45"/>'''

def body(shirt,extra=''):
    return f'''<path d="M70 410 q0 -110 80 -110 q80 0 80 110z" fill="{shirt}" stroke="#2d2a3e" stroke-width="5"/>{extra}'''

# 1: sunglasses, long light brown hair, black tank, hard hat, giant wrench
c1 = body('#1f1d2b') + head('#f2c7a5','#b98a63',
 '<path d="M42 150 q-10 150 20 230 l176 0 q30 -80 20 -230z" fill="#b98a63" stroke="#2d2a3e" stroke-width="5"/>',
 '',
 '''<g stroke="#2d2a3e" stroke-width="6" fill="#3b3b4f"><circle cx="105" cy="152" r="34" fill-opacity=".9"/><circle cx="195" cy="152" r="34" fill-opacity=".9"/><path d="M139 150 h22" fill="none"/></g>
<path d="M90 135 q10 -10 24 -8" stroke="#fff" stroke-width="5" fill="none" stroke-linecap="round" opacity=".7"/>''')
c1 = c1.replace('<ellipse cx="105" cy="150" rx="26"','<ellipse cx="105" cy="150" rx="26"') + hardhat('#ffd23f')
wrench = '''<g transform="translate(232 250) rotate(25)"><rect x="0" y="0" width="26" height="170" rx="10" fill="#9aa3b2" stroke="#2d2a3e" stroke-width="5"/><path d="M-22 -34 a40 40 0 1 1 70 0 l-18 22 l-8 -4 l-10 -20 l-12 10 l-6 18 z" fill="#9aa3b2" stroke="#2d2a3e" stroke-width="5"/></g>'''
c1 += wrench + '<circle cx="232" cy="300" r="16" fill="#f2c7a5" stroke="#2d2a3e" stroke-width="4"/>'

# 2: dark long hair center part, leopard top, nose stud, holding laptop with cart, party goggles
spots=''.join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="6" fill="#3b2a1a" transform="rotate({r} {x} {y})"/>' for x,y,r in [(100,330,20),(140,360,-10),(185,335,30),(120,390,15),(200,385,-20),(160,315,0),(90,375,-30)])
c2 = body('#e9c98a',spots) + head('#f7d6bd','#1d1822',
 '<path d="M40 150 q-14 140 14 230 l192 0 q28 -90 14 -230z" fill="#1d1822" stroke="#2d2a3e" stroke-width="5"/>',
 '<path d="M150 42 q-100 -6 -104 112 q40 -70 104 -72 q64 2 104 72 q-4 -118 -104 -112z" fill="#1d1822" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/>',
 '<circle cx="168" cy="196" r="5" fill="#ffd23f" stroke="#2d2a3e" stroke-width="2"/>',brow=-10)
c2 += '<circle cx="250" cy="170" r="10" fill="none" stroke="#ffd23f" stroke-width="5"/>'
laptop='''<g transform="translate(-10 255)"><rect x="0" y="0" width="150" height="100" rx="10" fill="#e5e7ff" stroke="#2d2a3e" stroke-width="5"/><rect x="12" y="12" width="126" height="70" rx="4" fill="#4f46e5"/>
<path d="M50 32 h10 l8 26 h36 l6 -18 h-46" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/><circle cx="72" cy="68" r="5" fill="#fff"/><circle cx="104" cy="68" r="5" fill="#fff"/>
<path d="M-12 100 h174 l-10 16 h-154z" fill="#9aa3b2" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/></g><circle cx="70" cy="368" r="15" fill="#f7d6bd" stroke="#2d2a3e" stroke-width="4"/><circle cx="150" cy="368" r="15" fill="#f7d6bd" stroke="#2d2a3e" stroke-width="4"/>'''
c2 += laptop

# 3: long dark brown hair, white tee, hoop earring, superhero cape + mask-less, tiny crown? use party hat
c3 = '<path d="M60 300 l-50 110 l280 0 l-50 -110z" fill="#ef4444" stroke="#2d2a3e" stroke-width="5"/>' + body('#ffffff','<path d="M120 330 q30 40 60 0" stroke="#c9c9d6" stroke-width="5" fill="none"/><path d="M130 360 l20 -28 l20 28 z" fill="#ffd23f" stroke="#2d2a3e" stroke-width="3"/>') + head('#e7b896','#1d1822',
 '<path d="M42 150 q-14 140 12 230 l192 0 q26 -90 12 -230z" fill="#2b1d17" stroke="#2d2a3e" stroke-width="5"/>',
 '<path d="M150 40 q-98 -4 -104 114 q36 -72 104 -74 q68 2 104 74 q-6 -118 -104 -114z" fill="#2b1d17" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/>',
 '',brow=-2)
c3 += '<circle cx="48" cy="205" r="18" fill="none" stroke="#ffd23f" stroke-width="6"/>'
c3 += '<path d="M90 70 l60 -110 l60 110z" fill="#7c3aed" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/><circle cx="150" cy="-42" r="16" fill="#ffd23f" stroke="#2d2a3e" stroke-width="4"/><circle cx="125" cy="40" r="7" fill="#ffd23f"/><circle cx="170" cy="20" r="7" fill="#f472b6"/>'
c3 += '<g transform="translate(-30 250) rotate(-20)"><rect x="0" y="0" width="22" height="90" rx="8" fill="#fbbf24" stroke="#2d2a3e" stroke-width="5"/><path d="M-6 0 l17 -50 l17 50z" fill="#f87171" stroke="#2d2a3e" stroke-width="5" stroke-linejoin="round"/></g>'

def wrap(c,x,y,s): return f'<g transform="translate({x} {y}) scale({s})">{c}</g>'
svg=f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1080 1080" width="1080" height="1080">
<defs><radialGradient id="g" cx="50%" cy="40%" r="75%"><stop offset="0" stop-color="#fff3b0"/><stop offset="1" stop-color="#ffb4d6"/></radialGradient></defs>
<rect width="1080" height="1080" fill="url(#g)"/>
<g opacity=".25" stroke="#4f46e5" stroke-width="6" fill="none">{''.join(f'<path d="M{540+300*__import__("math").cos(a/24*6.283):.0f} 560 L{540+1200*__import__("math").cos(a/24*6.283):.0f} {560+1200*__import__("math").sin(a/24*6.283):.0f}"/>' for a in range(24))}</g>
<g stroke="#2d2a3e" stroke-width="5" fill="#fff"><rect x="60" y="70" width="230" height="150" rx="14" transform="rotate(-8 175 145)"/><rect x="810" y="90" width="210" height="140" rx="14" transform="rotate(7 915 160)"/></g>
<g transform="rotate(-8 175 145)"><circle cx="90" cy="95" r="7" fill="#ef4444"/><circle cx="112" cy="95" r="7" fill="#fbbf24"/><circle cx="134" cy="95" r="7" fill="#22c55e"/><rect x="85" y="125" width="180" height="25" rx="6" fill="#c7d2fe"/><rect x="85" y="162" width="120" height="25" rx="6" fill="#fbcfe8"/></g>
<g transform="rotate(7 915 160)"><circle cx="840" cy="118" r="7" fill="#ef4444"/><circle cx="862" cy="118" r="7" fill="#fbbf24"/><circle cx="884" cy="118" r="7" fill="#22c55e"/><path d="M880 190 h16 l12 34 h50 l10 -26 h-66" fill="none" stroke="#4f46e5" stroke-width="9" stroke-linecap="round" stroke-linejoin="round"/></g>
{wrap(c2,20,390,1.02)}{wrap(c3,730,360,1.05)}{wrap(c1,360,330,1.15)}
<ellipse cx="540" cy="1045" rx="480" ry="22" fill="#000" opacity=".1"/>
</svg>'''
open('cartoon.svg','w').write(svg)

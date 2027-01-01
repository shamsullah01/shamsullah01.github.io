"""Original vector cover art for the Claude skills collections, drawn in code.

Writes assets/skills/covers/<slug>.svg (300x400). Each cover: a coloured gradient, a subtle pattern,
a soft glow and a topic illustration in the middle band. Titles are NOT in the SVG; the page overlays
them as real HTML text.

Run: python3 _build/skill_covers.py   (build_pages.py also calls write_all()).
"""
import math
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "skills", "covers")

W = 'stroke="#fff" stroke-width="4" stroke-linecap="round" stroke-linejoin="round" fill="none"'
W2 = 'stroke="#fff" stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round" fill="none"'
T = 'fill="#fff" fill-opacity=".12"'
T2 = 'fill="#fff" fill-opacity=".28"'


def acc(a=1):
    return f'fill="var(--a)" fill-opacity="{a}"'


def accs(w=4):
    return f'stroke="var(--a)" stroke-width="{w}" stroke-linecap="round" stroke-linejoin="round" fill="none"'


def lines(x, y, widths, gap=12, h=5):
    return "".join(f'<rect x="{x}" y="{y + i * gap}" width="{w}" height="{h}" rx="2.5" {T2}/>' for i, w in enumerate(widths))


def gear(cx, cy, r_out, r_in, teeth):
    pts = []
    for i in range(teeth * 4):
        a = 2 * math.pi * i / (teeth * 4)
        r = r_out if i % 4 in (1, 2) else r_in
        pts.append(f"{cx + r * math.cos(a):.1f},{cy + r * math.sin(a):.1f}")
    return "M" + " L".join(pts) + " Z"


# Illustrations drawn in a 200x200 box (placed at x=50, y=105 on the 300x400 cover).
ART = {
    "web-design": f"""
<rect x="5" y="20" width="190" height="150" rx="12" {T} {W}/>
<path d="M5 48H195" {W}/><circle cx="22" cy="34" r="4" fill="#fff"/><circle cx="36" cy="34" r="4" fill="#fff" fill-opacity=".6"/><circle cx="50" cy="34" r="4" fill="#fff" fill-opacity=".35"/>
<rect x="20" y="62" width="92" height="12" rx="4" {acc()}/>{lines(20, 82, [78, 60])}
<rect x="124" y="62" width="56" height="42" rx="6" {W2}/><path d="M128 100l14-16 10 10 8-7 16 13" {accs(2.5)}/>
<rect x="20" y="118" width="48" height="38" rx="6" {T2}/><rect x="76" y="118" width="48" height="38" rx="6" {T2}/><rect x="132" y="118" width="48" height="38" rx="6" {acc(.55)}/>
<path d="M150 150l22 40 5-16 16-4z" fill="#fff" stroke="#000" stroke-opacity=".25" stroke-width="2" stroke-linejoin="round"/>""",

    "video-editing": f"""
<rect x="15" y="8" width="170" height="100" rx="10" {T} {W}/>
<path d="M88 38v40l34-20z" {acc()}/>
<rect x="5" y="122" width="190" height="70" rx="8" {T} {W2}/>
<rect x="15" y="132" width="78" height="14" rx="4" {acc()}/><rect x="98" y="132" width="52" height="14" rx="4" {acc(.6)}/><rect x="155" y="132" width="30" height="14" rx="4" {T2}/>
<rect x="15" y="152" width="40" height="14" rx="4" {T2}/><rect x="60" y="152" width="96" height="14" rx="4" {T2}/>
<rect x="15" y="172" width="120" height="10" rx="4" fill="#fff" fill-opacity=".18"/>
<path d="M118 114v82" stroke="#fff" stroke-width="3"/><path d="M110 112h16l-8 9z" fill="#fff"/>""",

    "marketing": f"""
<path d="M30 80L120 40v120L30 120z" {T} {W}/><rect x="10" y="78" width="22" height="44" rx="6" {T2} {W2}/>
<path d="M55 124l12 44h18l-9-38" {W}/>
<path d="M136 72q14 28 0 56" {accs(5)}/><path d="M152 58q24 42 0 84" {accs(5)}/><path d="M168 44q34 56 0 112" {accs(4)} stroke-opacity=".6"/>
<circle cx="150" cy="20" r="6" {acc()}/><circle cx="178" cy="176" r="5" fill="#fff" fill-opacity=".5"/>""",

    "writing": f"""
<g transform="rotate(-7 90 100)"><rect x="25" y="15" width="120" height="165" rx="8" {T} {W}/>
{lines(42, 40, [86, 70, 86, 56], 16, 6)}<rect x="42" y="108" width="60" height="6" rx="3" {acc()}/>{lines(42, 124, [80, 66], 16, 6)}</g>
<path d="M188 18l-74 104-6 26 22-14 74-104z" {T2} {W}/><path d="M108 148l6-26 16 12z" {acc()}/><path d="M176 34l16 12" {W2}/>""",

    "coding": f"""
<rect x="5" y="15" width="190" height="165" rx="12" {T} {W}/><path d="M5 42H195" {W}/>
<circle cx="22" cy="29" r="4" fill="#fff"/><circle cx="36" cy="29" r="4" fill="#fff" fill-opacity=".6"/><circle cx="50" cy="29" r="4" fill="#fff" fill-opacity=".35"/>
<path d="M60 75L34 100l26 25" {W}/><path d="M112 66L90 134" {accs(5)}/><path d="M140 75l26 25-26 25" {W}/>
<path d="M22 156l10 7-10 7" {accs(3)}/><rect x="40" y="158" width="70" height="8" rx="4" {T2}/><rect x="116" y="158" width="8" height="10" fill="#fff"/>""",

    "graphics": f"""
<circle cx="52" cy="52" r="30" {acc(.55)}/><rect x="120" y="22" width="56" height="56" rx="6" transform="rotate(14 148 50)" {T2} {W2}/>
<path d="M20 170C55 60 145 60 180 170" {accs(6)}/>
<path d="M20 170L60 95M180 170L140 95" {W2} stroke-dasharray="4 6"/>
<circle cx="60" cy="95" r="7" fill="#fff"/><circle cx="140" cy="95" r="7" fill="#fff"/>
<rect x="12" y="162" width="16" height="16" rx="3" fill="#fff"/><rect x="172" y="162" width="16" height="16" rx="3" fill="#fff"/>
<path d="M92 118l20 34 4-14 14-4z" fill="#fff"/>""",

    "animation": f"""
<path d="M10 180H190" {W}/>
<path d="M20 40Q45 180 70 180Q95 80 120 180Q140 120 160 180Q172 150 184 180" {W2} stroke-dasharray="3 8"/>
<circle cx="24" cy="50" r="12" fill="#fff" fill-opacity=".15"/><circle cx="46" cy="128" r="12" fill="#fff" fill-opacity=".22"/>
<circle cx="95" cy="118" r="13" fill="#fff" fill-opacity=".3"/><circle cx="140" cy="142" r="14" fill="#fff" fill-opacity=".45"/>
<ellipse cx="160" cy="166" rx="18" ry="13" {acc()}/>
<path d="M150 30l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" fill="#fff"/><path d="M60 14l3 7 7 3-7 3-3 7-3-7-7-3 7-3z" {acc()}/>""",

    "social-media": f"""
<rect x="58" y="5" width="84" height="170" rx="16" {T} {W}/><path d="M88 17h24" {W2}/>
<circle cx="78" cy="38" r="8" {acc()}/>{lines(92, 33, [36], 10, 6)}
<rect x="70" y="52" width="60" height="50" rx="6" {T2}/><path d="M74 98l16-18 12 12 8-6 16 12" {W2}/>
{lines(70, 112, [60, 44], 12, 6)}
<path d="M170 60c-8-12-28-6-22 10l22 22 22-22c6-16-14-22-22-10z" {acc()}/>
<path d="M8 120h40a8 8 0 0 1 8 8v22a8 8 0 0 1-8 8H26l-12 10v-10H8a8 8 0 0 1-8-8v-22a8 8 0 0 1 8-8z" {T2} {W2}/>
<circle cx="18" cy="139" r="3" fill="#fff"/><circle cx="28" cy="139" r="3" fill="#fff"/><circle cx="38" cy="139" r="3" fill="#fff"/>
<path d="M160 140l8 16 16 2-12 11 3 16-15-8-15 8 3-16-12-11 16-2z" fill="#fff" fill-opacity=".85"/>""",

    "research": f"""
<rect x="20" y="30" width="95" height="125" rx="6" transform="rotate(-8 67 92)" {T}/>
<rect x="35" y="22" width="95" height="125" rx="6" {T} {W2}/>{lines(50, 42, [64, 50, 64, 40], 14, 5)}
<circle cx="120" cy="105" r="44" fill="var(--a)" fill-opacity=".25"/><circle cx="120" cy="105" r="44" {W} stroke-width="7"/>
<path d="M152 137l34 34" stroke="#fff" stroke-width="12" stroke-linecap="round"/>
<path d="M100 90a24 24 0 0 1 26-12" {W2}/>""",

    "productivity": f"""
<rect x="20" y="20" width="110" height="160" rx="10" {T} {W}/><rect x="50" y="10" width="50" height="20" rx="6" {T2} {W2}/>
<rect x="36" y="48" width="18" height="18" rx="4" {W2}/><path d="M39 57l5 5 9-11" {accs(3.5)}/>{lines(62, 54, [52], 0, 6)}
<rect x="36" y="82" width="18" height="18" rx="4" {W2}/><path d="M39 91l5 5 9-11" {accs(3.5)}/>{lines(62, 88, [44], 0, 6)}
<rect x="36" y="116" width="18" height="18" rx="4" {W2}/>{lines(62, 122, [52], 0, 6)}
<rect x="36" y="150" width="18" height="18" rx="4" {W2}/>{lines(62, 156, [36], 0, 6)}
<circle cx="155" cy="138" r="38" fill="var(--a)" fill-opacity=".9"/><circle cx="155" cy="138" r="38" {W}/>
<path d="M155 116v22l14 10" {W}/>""",

    "documents": f"""
<rect x="85" y="8" width="110" height="78" rx="8" {T} {W2}/><rect x="95" y="18" width="60" height="8" rx="3" fill="#fff" fill-opacity=".5"/>
<circle cx="170" cy="56" r="16" {acc(.8)}/><path d="M170 56V40a16 16 0 0 1 16 16z" fill="#fff"/>
<rect x="96" y="40" width="10" height="30" rx="2" {T2}/><rect x="112" y="50" width="10" height="20" rx="2" {T2}/><rect x="128" y="34" width="10" height="36" rx="2" {acc()}/>
<rect x="8" y="60" width="120" height="96" rx="8" fill="#0b1626" fill-opacity=".55" {W}/>
<path d="M8 84h120M8 108h120M8 132h120M48 60v96M88 60v96" {W2} stroke-opacity=".7"/><rect x="50" y="86" width="36" height="20" {acc(.7)}/>
<rect x="118" y="100" width="76" height="92" rx="6" fill="#fff" fill-opacity=".92"/>
<rect x="130" y="114" width="40" height="6" rx="3" {acc()}/><rect x="130" y="128" width="52" height="5" rx="2.5" fill="#000" fill-opacity=".2"/><rect x="130" y="140" width="46" height="5" rx="2.5" fill="#000" fill-opacity=".2"/><rect x="130" y="152" width="52" height="5" rx="2.5" fill="#000" fill-opacity=".2"/><rect x="130" y="164" width="30" height="5" rx="2.5" fill="#000" fill-opacity=".2"/>""",

    "data": f"""
<path d="M15 10v170h175" {W}/>
<rect x="35" y="120" width="24" height="58" rx="4" {T2}/><rect x="70" y="95" width="24" height="83" rx="4" {acc(.6)}/>
<rect x="105" y="105" width="24" height="73" rx="4" {T2}/><rect x="140" y="60" width="24" height="118" rx="4" {acc()}/>
<path d="M30 100L70 70l40 20 45-60" {W}/><circle cx="30" cy="100" r="6" fill="#fff"/><circle cx="70" cy="70" r="6" fill="#fff"/><circle cx="110" cy="90" r="6" fill="#fff"/>
<path d="M155 30l-2 18M155 30l-17 6" {W}/>""",

    "seo": f"""
<rect x="5" y="15" width="190" height="42" rx="21" {T} {W}/><circle cx="32" cy="35" r="9" {W2}/><path d="M39 42l8 8" {W2}/>
{lines(58, 33, [90], 0, 6)}
<rect x="5" y="72" width="150" height="34" rx="8" {acc(.9)}/><rect x="16" y="81" width="80" height="6" rx="3" fill="#fff"/><rect x="16" y="93" width="110" height="5" rx="2.5" fill="#fff" fill-opacity=".6"/>
<rect x="5" y="114" width="150" height="30" rx="8" {T}/>{lines(16, 122, [70, 100], 10, 5)}
<rect x="5" y="152" width="150" height="30" rx="8" {T}/>{lines(16, 160, [60, 90], 10, 5)}
<path d="M178 180V80" {W}/><path d="M162 96l16-18 16 18" {W}/>""",

    "advertising": f"""
<rect x="10" y="15" width="180" height="105" rx="8" {T} {W}/>
<circle cx="70" cy="68" r="38" {W2}/><circle cx="70" cy="68" r="25" {acc(.45)}/><circle cx="70" cy="68" r="12" {acc()}/>
<path d="M132 30l-55 35" {W}/><path d="M132 30l-3 12 12-3z" fill="#fff"/>
{lines(120, 60, [56, 44, 50], 14, 6)}
<path d="M50 120v65M150 120v65M30 185h40M130 185h40" {W}/>
<path d="M40 8l10 7M100 4v10M160 8l-10 7" {accs(3)}/>""",

    "sales": f"""
<path d="M10 30h180l-40 50H50z" {acc()}/><path d="M50 86h100l-28 40H78z" {acc(.6)}/><path d="M78 132h44l-10 30H88z" fill="#fff" fill-opacity=".5"/>
<path d="M10 30h180l-40 50H50zM50 86h100l-28 40H78zM78 132h44l-10 30H88z" {W2}/>
<path d="M100 168v24M90 182l10 10 10-10" {W}/>
<circle cx="40" cy="12" r="7" fill="#fff"/><circle cx="80" cy="8" r="7" fill="#fff" fill-opacity=".7"/><circle cx="120" cy="12" r="7" fill="#fff"/><circle cx="160" cy="8" r="7" fill="#fff" fill-opacity=".7"/>""",

    "product": f"""
<path d="M12 22h176" {W2} stroke-dasharray="2 8"/><circle cx="30" cy="22" r="8" {acc()}/><circle cx="100" cy="22" r="8" fill="#fff"/><circle cx="170" cy="22" r="8" fill="#fff" fill-opacity=".4"/>
<rect x="5" y="45" width="58" height="145" rx="8" {T} {W2}/><rect x="71" y="45" width="58" height="145" rx="8" {T} {W2}/><rect x="137" y="45" width="58" height="145" rx="8" {T} {W2}/>
<rect x="13" y="58" width="42" height="28" rx="5" {acc()}/><rect x="13" y="94" width="42" height="28" rx="5" fill="#fff" fill-opacity=".3"/><rect x="13" y="130" width="42" height="28" rx="5" fill="#fff" fill-opacity=".3"/>
<rect x="79" y="58" width="42" height="28" rx="5" {acc(.6)}/><rect x="79" y="94" width="42" height="28" rx="5" fill="#fff" fill-opacity=".3"/>
<rect x="145" y="58" width="42" height="28" rx="5" fill="#fff" fill-opacity=".55"/><path d="M156 72l6 6 12-12" stroke="#0b1626" stroke-width="3" fill="none" stroke-linecap="round"/>""",

    "business": f"""
<rect x="20" y="10" width="40" height="90" {T}/><rect x="70" y="30" width="34" height="70" {T}/><rect x="140" y="0" width="44" height="100" {T}/>
<path d="M28 22h8M44 22h8M28 38h8M44 38h8M148 14h8M164 14h8M148 30h8M164 30h8" stroke="#fff" stroke-opacity=".35" stroke-width="4"/>
<rect x="25" y="80" width="150" height="105" rx="12" fill="var(--a)" fill-opacity=".95"/><rect x="25" y="80" width="150" height="105" rx="12" {W}/>
<path d="M75 80V66a8 8 0 0 1 8-8h34a8 8 0 0 1 8 8v14" {W}/><path d="M25 122h150" {W}/>
<rect x="88" y="112" width="24" height="20" rx="4" fill="#fff"/>""",

    "ecommerce": f"""
<path d="M5 30h26l22 100h105l20-72H44" {W}/><path d="M53 130l-8 22h118" {W}/>
<circle cx="66" cy="172" r="11" fill="#fff"/><circle cx="148" cy="172" r="11" fill="#fff"/>
<rect x="62" y="70" width="40" height="44" rx="4" {acc()}/><rect x="108" y="78" width="34" height="36" rx="4" fill="#fff" fill-opacity=".45"/>
<path d="M150 8h38v38l-36 36-38-38z" fill="var(--a)" fill-opacity=".95"/><path d="M150 8h38v38l-36 36-38-38z" {W2}/><circle cx="176" cy="22" r="5" fill="#fff"/>""",

    "n8n": f"""
<path d="M52 48C90 48 80 100 118 100M52 152C90 152 80 100 118 100M160 100C176 100 168 50 184 50M160 100C176 100 168 150 184 150" {W2}/>
<rect x="5" y="28" width="50" height="40" rx="10" {acc()}/><rect x="5" y="132" width="50" height="40" rx="10" fill="#fff" fill-opacity=".45"/>
<rect x="112" y="78" width="50" height="44" rx="12" fill="#fff"/><path d="M128 100h18M137 91v18" stroke="var(--a)" stroke-width="4" stroke-linecap="round"/>
<circle cx="184" cy="50" r="12" {acc(.8)}/><circle cx="184" cy="150" r="12" fill="#fff" fill-opacity=".5"/>
<circle cx="55" cy="48" r="4" fill="#fff"/><circle cx="55" cy="152" r="4" fill="#fff"/><circle cx="112" cy="100" r="4" fill="#fff"/><circle cx="162" cy="100" r="4" fill="#fff"/>""",

    "careers": f"""
<rect x="35" y="10" width="120" height="175" rx="10" {T} {W}/>
<circle cx="95" cy="52" r="20" {acc()}/><path d="M60 100a35 30 0 0 1 70 0" {acc()}/>
{lines(55, 116, [80, 64, 80, 50], 14, 6)}
<circle cx="160" cy="150" r="30" fill="#fff"/><path d="M146 150l10 10 18-20" stroke="var(--a)" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>""",

    "learning": f"""
<path d="M100 78l-90 -34 90-34 90 34z" fill="#fff" fill-opacity=".95"/><path d="M50 60v30c0 14 100 14 100 0V60" fill="var(--a)" fill-opacity=".85"/>
<path d="M170 52v36" {W}/><circle cx="170" cy="92" r="6" {acc()}/>
<path d="M100 112c-30-14-60-14-90-6v78c30-8 60-8 90 6 30-14 60-14 90-6v-78c-30-8-60-8-90 6z" {T} {W}/><path d="M100 112v78" {W}/>
{lines(24, 124, [60, 52, 60], 14, 5)}<rect x="114" y="124" width="60" height="5" rx="2.5" {acc()}/>{lines(114, 138, [52, 60], 14, 5)}""",

    "finance": f"""
<path d="M15 10v170h175" {W2}/>
<path d="M25 150l40-40 30 24 70-80" {accs(6)}/><path d="M142 50h24v24" {accs(6)}/>
<ellipse cx="70" cy="176" rx="34" ry="9" fill="#fff"/><rect x="36" y="150" width="68" height="26" fill="#fff"/><ellipse cx="70" cy="150" rx="34" ry="9" fill="#fff"/>
<path d="M36 162a34 9 0 0 0 68 0" stroke="#000" stroke-opacity=".15" stroke-width="2" fill="none"/>
<ellipse cx="140" cy="176" rx="30" ry="8" {acc()}/><rect x="110" y="140" width="60" height="36" {acc()}/><ellipse cx="140" cy="140" rx="30" ry="8" fill="#fff" fill-opacity=".9"/>
<path d="M110 152a30 8 0 0 0 60 0M110 164a30 8 0 0 0 60 0" stroke="#000" stroke-opacity=".15" stroke-width="2" fill="none"/>""",

    "legal": f"""
<path d="M100 20v150M60 184h80M100 170l-20 14M100 170l20 14" {W}/>
<path d="M30 50h140" {W}/><circle cx="100" cy="20" r="8" fill="#fff"/>
<path d="M30 50l-22 56M30 50l22 56M170 50l-22 56M170 50l22 56" {W2}/>
<path d="M6 106h48a24 18 0 0 1-48 0z" {acc()}/><path d="M146 106h48a24 18 0 0 1-48 0z" {acc()}/>
<path d="M6 106h48M146 106h48" {W2}/>""",

    "support": f"""
<path d="M32 104V84a58 58 0 0 1 116 0v20" {W} stroke-width="7"/>
<rect x="18" y="96" width="30" height="50" rx="12" {acc()}/><rect x="132" y="96" width="30" height="50" rx="12" {acc()}/>
<path d="M147 146c0 24-20 34-46 34" {W}/><rect x="84" y="172" width="22" height="14" rx="7" fill="#fff"/>
<path d="M132 10h56a10 10 0 0 1 10 10v26a10 10 0 0 1-10 10h-34l-14 12V56h-8a10 10 0 0 1-10-10V20a10 10 0 0 1 10-10z" fill="#fff" fill-opacity=".92"/>
<circle cx="146" cy="33" r="4" fill="var(--a)"/><circle cx="160" cy="33" r="4" fill="var(--a)"/><circle cx="174" cy="33" r="4" fill="var(--a)"/>""",

    "academic": f"""
<ellipse cx="100" cy="100" rx="90" ry="32" transform="rotate(30 100 100)" {W2} stroke-opacity=".55"/>
<ellipse cx="100" cy="100" rx="90" ry="32" transform="rotate(-30 100 100)" {W2} stroke-opacity=".55"/>
<path d="M80 20h40M86 20v52l-44 92a10 10 0 0 0 9 14h98a10 10 0 0 0 9-14l-44-92V20" fill="#fff" fill-opacity=".1"/>
<path d="M60 128h80l19 40a10 10 0 0 1-9 14H51a10 10 0 0 1-9-14z" {acc()}/>
<path d="M80 20h40M86 20v52l-44 92a10 10 0 0 0 9 14h98a10 10 0 0 0 9-14l-44-92V20" {W}/>
<circle cx="90" cy="150" r="6" fill="#fff" fill-opacity=".8"/><circle cx="112" cy="140" r="4" fill="#fff" fill-opacity=".8"/><circle cx="104" cy="112" r="5" fill="#fff" fill-opacity=".6"/>""",

    "pr": f"""
<rect x="74" y="10" width="52" height="96" rx="26" fill="#fff" fill-opacity=".95"/>
<path d="M74 44h20M74 62h20M74 80h20M106 44h20M106 62h20M106 80h20" stroke="var(--a)" stroke-width="3"/>
<path d="M58 84a42 42 0 0 0 84 0" {W}/><path d="M100 126v40M72 186h56M100 166v20" {W}/>
<path d="M46 40q-14 26 0 52M30 28q-24 38 0 76M154 40q14 26 0 52M170 28q24 38 0 76" {accs(5)}/>""",

    "claude-setup": f"""
<path d="{gear(78, 100, 58, 46, 10)}" fill="var(--a)" fill-opacity=".9"/><path d="{gear(78, 100, 58, 46, 10)}" {W2}/>
<circle cx="78" cy="100" r="18" fill="#0b1626" fill-opacity=".6" {W}/>
<path d="{gear(152, 46, 30, 23, 8)}" fill="#fff" fill-opacity=".9"/><circle cx="152" cy="46" r="9" fill="var(--a)"/>
<path d="M130 170l44-44" stroke="#fff" stroke-width="12" stroke-linecap="round"/><path d="M182 118a16 16 0 1 1-10-10l-8 8 4 6 6 4z" fill="#fff"/>
<path d="M170 164l4 10 10 4-10 4-4 10-4-10-10-4 10-4z" {acc()}/>""",
}

PATTERNS = [
    '<pattern id="p" width="24" height="24" patternUnits="userSpaceOnUse"><circle cx="12" cy="12" r="1.4" fill="#fff" fill-opacity=".14"/></pattern>',
    '<pattern id="p" width="22" height="22" patternUnits="userSpaceOnUse"><path d="M0 22L22 0" stroke="#fff" stroke-opacity=".07" stroke-width="2"/></pattern>',
    '<pattern id="p" width="30" height="30" patternUnits="userSpaceOnUse"><circle cx="15" cy="15" r="10" fill="none" stroke="#fff" stroke-opacity=".06"/></pattern>',
    '<pattern id="p" width="26" height="26" patternUnits="userSpaceOnUse"><path d="M0 .5H26M.5 0V26" stroke="#fff" stroke-opacity=".06"/></pattern>',
]


def dedupe(svg):
    """Merge repeated attributes in a tag: a real fill beats fill="none"; otherwise the later value wins."""
    import re

    def fix(m):
        name, attrs, end = m.group(1), m.group(2), m.group(3)
        out = {}
        for k, v in re.findall(r'([\w:-]+)="([^"]*)"', attrs):
            if k == "fill" and v == "none" and k in out:
                continue
            if k == "fill-opacity" and "fill" in out and out.get("fill") == "none":
                pass
            out[k] = v
        if out.get("fill") == "none":
            out.pop("fill-opacity", None)
        return "<" + name + "".join(f' {k}="{v}"' for k, v in out.items()) + end
    return re.sub(r"<([a-zA-Z]+)((?:\s+[\w:-]+=\"[^\"]*\")+)\s*(/?>)", fix, svg)


def hues(i, n):
    h = round(i * 360 / n + 200) % 360
    return h, (h + 35) % 360, (h + 180) % 360


def cover_svg(slug, i, n):
    h, h2, ha = hues(i, n)
    a = f"hsl({ha} 95% 72%)"
    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 400" width="300" height="400">
<defs><linearGradient id="g" x1="0" y1="0" x2=".6" y2="1"><stop offset="0" stop-color="hsl({h} 55% 40%)"/><stop offset="1" stop-color="hsl({h2} 60% 12%)"/></linearGradient>
<radialGradient id="l" cx=".5" cy=".5" r=".5"><stop offset="0" stop-color="{a}" stop-opacity=".35"/><stop offset="1" stop-color="{a}" stop-opacity="0"/></radialGradient>
{PATTERNS[i % len(PATTERNS)]}</defs>
<rect width="300" height="400" fill="url(#g)"/><rect width="300" height="400" fill="url(#p)"/>
<circle cx="150" cy="150" r="125" fill="url(#l)"/>
<g transform="translate(62 62) scale(.88)">{ART[slug].strip().replace('var(--a)', a)}</g>
</svg>
"""


def write_all(slugs=None):
    import claude_skills as CS
    os.makedirs(OUT, exist_ok=True)
    cols = [c[0] for c in CS.COLLECTIONS]
    for i, slug in enumerate(cols):
        svg = dedupe(cover_svg(slug, i, len(cols)))
        path = os.path.join(OUT, f"{slug}.svg")
        if not os.path.exists(path) or open(path, encoding="utf-8").read() != svg:
            with open(path, "w", encoding="utf-8", newline="\n") as f:
                f.write(svg)
    return cols


if __name__ == "__main__":
    import sys
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    print(len(write_all()), "covers written to", OUT)

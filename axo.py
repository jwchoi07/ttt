"""Axo, the axolotl mascot (flat Duolingo-style SVG, v1 design).

    import axo
    axo.svg("correct")          # moods: default, correct, wrong, celebrate, think
    axo.svg("default", peek=True)  # head only, for post-it corners
"""

C = dict(body="#F7B6D2", bodyS="#E68BB5", belly="#FFE4F0", gill="#C0157A", gillS="#8E0F5A",
         dark="#2A1020", cheek="#F06AA8", yellow="#FFC93C", cream="#FFF4E8")


def _gill(a, tip, glow):
    halo = f'<circle cx="-44" cy="0" r="14" fill="{C["yellow"]}" opacity=".35"/>' if glow else ""
    return (f'<g transform="rotate({a})">'
            f'<rect x="-50" y="-5" width="54" height="16" rx="8" fill="{C["gillS"]}"/>'
            f'<rect x="-50" y="-8" width="54" height="16" rx="8" fill="{C["gill"]}"/>{halo}'
            f'<circle cx="-44" cy="0" r="9" fill="{tip}"/>'
            f'<circle cx="-47" cy="-3" r="2.6" fill="#fff" opacity=".7"/></g>')


def _gills(angles, tip, glow):
    s = "".join(_gill(a, tip, glow) for a in angles)
    return (f'<g transform="translate(56,92)">{s}</g>'
            f'<g transform="translate(240,0) scale(-1,1)"><g transform="translate(56,92)">{s}</g></g>')


def _eyes(t):
    d = C["dark"]
    hl = lambda x, y: f'<circle cx="{x + 4}" cy="{y - 5}" r="4.5" fill="#fff"/><circle cx="{x - 4}" cy="{y + 4}" r="2" fill="#fff"/>'
    if t == "happy":
        return f'<path d="M76 110 Q88 95 100 110 M140 110 Q152 95 164 110" stroke="{d}" stroke-width="6" stroke-linecap="round" fill="none"/>'
    if t == "worried":
        return (f'<circle cx="88" cy="108" r="10.5" fill="{d}"/><circle cx="152" cy="108" r="10.5" fill="{d}"/>{hl(88, 109)}{hl(152, 109)}'
                f'<path d="M77 93 L98 87 M142 87 L163 93" stroke="{d}" stroke-width="4.5" stroke-linecap="round"/>')
    if t == "look":
        return (f'<circle cx="88" cy="106" r="12" fill="{d}"/><circle cx="152" cy="106" r="12" fill="{d}"/>'
                '<circle cx="93" cy="100" r="4.5" fill="#fff"/><circle cx="157" cy="100" r="4.5" fill="#fff"/>')
    return f'<circle cx="88" cy="106" r="12" fill="{d}"/><circle cx="152" cy="106" r="12" fill="{d}"/>{hl(88, 106)}{hl(152, 106)}'


def _mouth(t):
    s = f'stroke="{C["gillS"]}" stroke-width="4.5" stroke-linecap="round" stroke-linejoin="round" fill="none"'
    d = C["dark"]
    if t == "open":
        return (f'<path d="M104 124 L136 124 Q134 146 120 146 Q106 146 104 124Z" fill="{d}" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>'
                f'<ellipse cx="120" cy="140" rx="8" ry="4" fill="{C["cheek"]}"/>')
    if t == "big":
        return (f'<path d="M100 121 L140 121 Q138 153 120 153 Q102 153 100 121Z" fill="{d}" stroke="{d}" stroke-width="3" stroke-linejoin="round"/>'
                f'<ellipse cx="120" cy="146" rx="10" ry="5" fill="{C["cheek"]}"/>')
    if t == "wobble":
        return f'<path d="M106 132 q4 -5 7 0 t7 0 t7 0 t7 0" {s}/>'
    if t == "hmm":
        return f'<path d="M113 131 L131 127" {s}/>'
    return f'<path d="M104 125 Q120 139 136 125" {s}/>'


def _arms(t):
    def a(cx, cy, r):
        return (f'<ellipse cx="{cx}" cy="{cy + 3}" rx="9.5" ry="16" fill="{C["bodyS"]}" transform="rotate({r} {cx} {cy})"/>'
                f'<ellipse cx="{cx}" cy="{cy}" rx="9.5" ry="16" fill="{C["body"]}" transform="rotate({r} {cx} {cy})"/>')
    if t == "up":
        return a(70, 158, -40) + a(170, 158, 40)
    if t == "chin":
        return a(80, 182, 22) + a(146, 148, -35)
    return a(80, 182, 22) + a(160, 182, -22)


def _hat():
    g, gs = C["gill"], C["gillS"]
    return (f'<g transform="rotate(12 122 46)">'
            f'<path d="M104 48 L140 48 L123 12Z" fill="{gs}" stroke="{gs}" stroke-width="9" stroke-linejoin="round" transform="translate(0,3)"/>'
            f'<path d="M104 48 L140 48 L123 12Z" fill="{g}" stroke="{g}" stroke-width="9" stroke-linejoin="round"/>'
            f'<circle cx="116" cy="40" r="3.2" fill="{C["cream"]}"/><circle cx="130" cy="38" r="3.2" fill="{C["cream"]}"/>'
            f'<circle cx="123" cy="27" r="3.2" fill="{C["cream"]}"/><circle cx="123" cy="7" r="7.5" fill="{C["yellow"]}"/></g>')


def _plus(x, y, c, s=7):
    return f'<path d="M{x - s} {y} L{x + s} {y} M{x} {y - s} L{x} {y + s}" stroke="{c}" stroke-width="4" stroke-linecap="round"/>'


def _confetti():
    pts = [(28, 40, C["yellow"]), (206, 34, C["gill"]), (214, 110, C["yellow"]), (22, 150, C["gill"]),
           (60, 20, C["cheek"]), (190, 200, C["yellow"]), (36, 206, C["cheek"])]
    out = ""
    for i, (x, y, c) in enumerate(pts):
        out += (f'<rect x="{x - 6}" y="{y - 3}" width="12" height="6" rx="3" fill="{c}" transform="rotate({i * 40} {x} {y})"/>'
                if i % 2 else f'<circle cx="{x}" cy="{y}" r="5" fill="{c}"/>')
    return out


MOODS = {
    "default": {},
    "correct": dict(eyes="happy", mouth="open", tip=C["yellow"], glow=True,
                    extra=_plus(206, 70, C["yellow"]) + _plus(32, 74, C["yellow"], 5)),
    "wrong": dict(eyes="worried", mouth="wobble", gills=(14, -14, -42),
                  extra='<path d="M182 64 Q191 79 182 86 Q173 79 182 64Z" fill="#9AD3F5"/>'),
    "celebrate": dict(eyes="happy", mouth="big", gills=(52, 24, -4), tip=C["yellow"], glow=True, arms="up",
                      extra=_confetti()),
    "think": dict(eyes="look", mouth="hmm", arms="chin",
                  extra="".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{C["belly"]}" stroke="{C["body"]}" stroke-width="2"/>'
                                for x, y, r in ((188, 58, 4), (200, 42, 6), (214, 22, 9)))),
}


def svg(mood: str = "default", peek: bool = False, size: str = "100%") -> str:
    o = dict(eyes="dot", mouth="smile", gills=(34, 6, -24), tip=C["gillS"], glow=False, arms="down", hat=True, extra="")
    o.update(MOODS.get(mood, {}))
    if peek:
        o.update(hat=False, extra="")
    vb = "16 30 208 150" if peek else "0 0 240 240"
    up = o["arms"] != "down"
    b, bs = C["body"], C["bodyS"]
    return (f'<svg viewBox="{vb}" width="{size}" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Axo">'
            f'<path d="M150 198 Q196 208 207 170" stroke="{bs}" stroke-width="24" stroke-linecap="round" fill="none"/>'
            f'<path d="M150 194 Q194 204 205 166" stroke="{b}" stroke-width="22" stroke-linecap="round" fill="none"/>'
            f'{_gills(o["gills"], o["tip"], o["glow"])}'
            f'<ellipse cx="100" cy="216" rx="14" ry="8" fill="{bs}"/><ellipse cx="140" cy="216" rx="14" ry="8" fill="{bs}"/>'
            f'<ellipse cx="120" cy="183" rx="45" ry="36" fill="{bs}"/>'
            f'<ellipse cx="120" cy="178" rx="45" ry="36" fill="{b}"/>'
            f'<ellipse cx="120" cy="188" rx="26" ry="20" fill="{C["belly"]}"/>'
            f'{"" if up else _arms(o["arms"])}'
            f'<ellipse cx="120" cy="111" rx="76" ry="60" fill="{bs}"/>'
            f'<ellipse cx="120" cy="104" rx="76" ry="60" fill="{b}"/>'
            f'<ellipse cx="82" cy="68" rx="18" ry="7" fill="#fff" opacity=".45" transform="rotate(-22 82 68)"/>'
            f'<ellipse cx="70" cy="128" rx="11" ry="6.5" fill="{C["cheek"]}" opacity=".55"/>'
            f'<ellipse cx="170" cy="128" rx="11" ry="6.5" fill="{C["cheek"]}" opacity=".55"/>'
            f'{_eyes(o["eyes"])}{_mouth(o["mouth"])}{_hat() if o["hat"] else ""}'
            f'{_arms(o["arms"]) if up else ""}{o["extra"]}</svg>')


# ---------------------------------------------------------------- filled party-item stickers
ITEM_ART = {
    "candle": f'<rect x="26" y="26" width="12" height="30" rx="4" fill="{C["gill"]}"/><rect x="26" y="33" width="12" height="4" fill="{C["cream"]}"/>'
              f'<rect x="26" y="44" width="12" height="4" fill="{C["cream"]}"/><path d="M32 6 Q41 19 32 23 Q23 19 32 6Z" fill="{C["yellow"]}"/>',
    "balloon": f'<path d="M32 46 Q30 54 35 60" stroke="#c9a3b6" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
               f'<ellipse cx="32" cy="25" rx="16" ry="19" fill="{C["gill"]}"/><circle cx="32" cy="45" r="3.5" fill="{C["gillS"]}"/>'
               '<ellipse cx="25" cy="17" rx="4" ry="6" fill="#fff" opacity=".45" transform="rotate(-20 25 17)"/>',
    "cake": f'<rect x="12" y="34" width="40" height="22" rx="7" fill="{C["body"]}"/><rect x="12" y="30" width="40" height="11" rx="5.5" fill="{C["gill"]}"/>'
            f'<rect x="30" y="16" width="4" height="14" rx="2" fill="{C["cream"]}"/><path d="M32 5 Q37 12 32 15 Q27 12 32 5Z" fill="{C["yellow"]}"/>',
    "gift": f'<rect x="14" y="28" width="36" height="28" rx="6" fill="{C["gill"]}"/><rect x="11" y="22" width="42" height="11" rx="5" fill="{C["gillS"]}"/>'
            f'<rect x="29" y="22" width="6" height="34" fill="{C["cream"]}"/><circle cx="26" cy="17" r="6" fill="{C["yellow"]}"/>'
            f'<circle cx="38" cy="17" r="6" fill="{C["yellow"]}"/>',
}


def item(name: str, size: int = 40) -> str:
    return f'<svg viewBox="0 0 64 64" width="{size}" height="{size}">{ITEM_ART[name]}</svg>'

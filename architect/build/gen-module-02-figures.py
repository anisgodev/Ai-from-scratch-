# Generates the SVG figures and worked numbers of Architect Module 2 and fills
# the {{PLACEHOLDERS}} in module-02.src.html.
# Usage: python3 architect/build/gen-module-02-figures.py <src.html> <out.html>
import math, sys
src, out = sys.argv[1], sys.argv[2]
s = open(src).read()
f = lambda v: f"{v:.1f}"
R = {}
INK = "#1b2333"; MUT = "#5b6577"; BLUE = "#1e3a8a"; TEAL = "#0f766e"; ORA = "#ea580c"
BG = "#f6f8fb"; LBL = "#eef2ff"; PUR = "#6d28d9"; RED = "#c62828"; TSOFT = "#e3f5f2"; OSOFT = "#fff1e6"; PSOFT = "#f1ebfd"


def T(x, y, t, size=10.5, fill=INK, anchor="start", weight=None, extra=""):
    w = f' font-weight="{weight}"' if weight else ''
    return f'<text x="{f(x)}" y="{f(y)}" font-size="{size}" fill="{fill}" text-anchor="{anchor}"{w}{extra}>{t}</text>'


ARR = lambda i, col: f'<marker id="{i}" markerWidth="8" markerHeight="8" refX="7" refY="4" orient="auto"><path d="M0,0 L8,4 L0,8 Z" fill="{col}"/></marker>'


def arrow(x1, y1, x2, y2, mk="ma", col=MUT, w=1.6, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<line x1="{f(x1)}" y1="{f(y1)}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="{w}" marker-end="url(#{mk})"{d}/>'


def rbox(x, y, w, h, fill, stroke, rx=8, sw=1.5, dash=None):
    d = f' stroke-dasharray="{dash}"' if dash else ''
    return f'<rect x="{f(x)}" y="{f(y)}" width="{f(w)}" height="{f(h)}" rx="{rx}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}"{d}/>'


def lines(o, x, y, ts, size=10, fill=INK, anchor="middle", weight=None, lh=13):
    for k, t in enumerate(ts):
        o.append(T(x, y + k * lh, t, size, fill, anchor, weight))


def card(o, x, y, w, h, title, sub, fill, stroke, tcol, size=10.5):
    o.append(rbox(x, y, w, h, fill, stroke))
    if sub:
        o.append(T(x + w / 2, y + h / 2 - 2, title, size, tcol, "middle", "800"))
        lines(o, x + w / 2, y + h / 2 + 12, sub if isinstance(sub, list) else [sub], 8.8, MUT, lh=11)
    else:
        o.append(T(x + w / 2, y + h / 2 + 4, title, size, tcol, "middle", "800"))


def mk_def(*ids):
    cols = {"ma": MUT, "mo": ORA, "mt": TEAL, "mb": BLUE, "mr": RED, "mp": PUR}
    return '<defs>' + ''.join(ARR(i, cols[i]) for i in ids) + '</defs>'



DEF = mk_def("ma", "mo", "mt", "mb", "mr", "mp")
GRN = "#15803d"

# ================= worked numbers =================
IN, OUT = 1200, 200
PL = (3.00, 15.00); PS = (0.25, 1.25)
cost = lambda p, i=IN, o=OUT: i * p[0] / 1e6 + o * p[1] / 1e6
cL, cS = cost(PL), cost(PS)
cC = cost(PS, 300, 5)               # router classification call on the small model
SHARE = 0.70
cR = SHARE * cS + (1 - SHARE) * cL + cC
ESC = 0.25
cK = cS + ESC * cL                  # cascade: always small, escalate 25%
REQ_DAY = 60000; MONTH = REQ_DAY * 30
money = lambda v: f"{v:,.0f}"
R.update(dict(
    REQ=f"{REQ_DAY:,}", MONTHREQ=f"{MONTH/1e6:.1f} million", IN=f"{IN:,}", OUT=f"{OUT:,}",
    CL=f"{cL:.4f}", CS=f"{cS:.5f}", CC=f"{cC:.6f}", CR=f"{cR:.5f}", CK=f"{cK:.5f}",
    ML=money(cL * MONTH), MS=money(cS * MONTH), MR=money(cR * MONTH), MK=money(cK * MONTH),
    SR=f"{1 - cR / cL:.0%}", SK=f"{1 - cK / cL:.0%}"))
# availability
MIN = 30 * 24 * 60
a1, a2 = 0.995, 0.999
both = 1 - (1 - a1) ** 2
R.update(dict(D1=f"{(1 - a1) * MIN:.0f}", D2=f"{(1 - a2) * MIN:.0f}", D3=f"{(1 - both) * MIN:.1f}", AB=f"{both * 100:.4f}"))
# retries in the latency budget
T_ATT, B1, B2 = 4.0, 0.5, 1.0
worst = T_ATT + B1 + T_ATT + B2 + T_ATT
R['WORST'] = f"{worst:.1f}"
T2, B = 2.0, 0.5
worst2 = T2 + B + T2 + 2.0 + 0.4  # primary, backoff, retry, secondary TTFT, ...
R['WORST2'] = f"{T2 + B + T2:.1f}"
# semantic cache
hit = lambda t: 0.50 * (1 - 1 / (1 + math.exp(-(t - 0.95) / 0.02)))
wrong = lambda t: 0.10 * (1 - 1 / (1 + math.exp(-(t - 0.88) / 0.015)))
TH = 0.92
R.update(dict(TH=f"{TH:.2f}", HIT=f"{hit(TH):.0%}", WRONG=f"{wrong(TH):.1%}",
              HIT85=f"{hit(0.85):.0%}", WRONG85=f"{wrong(0.85):.1%}", HIT97=f"{hit(0.97):.0%}"))
FAQ_SHARE = 0.60   # share of traffic that is cacheable (not personal)
eff = FAQ_SHARE * hit(TH)
R.update(dict(FAQ=f"{FAQ_SHARE:.0%}", EFF=f"{eff:.0%}", MRC=money(cR * MONTH * (1 - eff)),
              WRONGN=f"{MONTH * FAQ_SHARE * wrong(TH):,.0f}"))

# ================= COVERART =================
o = []
cx, cy = 200, 120
for k in range(7):
    a = -math.pi / 2 + k * 2 * math.pi / 7
    x, y = cx + 120 * math.cos(a), cy + 95 * math.sin(a)
    o.append(f'<line x1="{cx}" y1="{cy}" x2="{f(x)}" y2="{f(y)}" stroke="rgba(255,255,255,0.45)" stroke-width="1.4" stroke-dasharray="4 3"/>')
    o.append(f'<circle cx="{f(x)}" cy="{f(y)}" r="{14 if k % 2 else 10}" fill="rgba(255,255,255,{0.10 if k % 2 else 0.22})" stroke="rgba(255,255,255,0.7)"/>')
o.append(f'<circle cx="{cx}" cy="{cy}" r="36" fill="#fdba74" fill-opacity="0.9"/>')
o.append(f'<text x="{cx}" y="{cy + 4}" font-size="11" font-weight="800" fill="#0f2f2e" text-anchor="middle">GATEWAY</text>')
R['COVERART'] = "\n    ".join(o)

# ================= SPAGHETTI (2.1) =================
o = [DEF]
svc = ["Chat app", "E-mail triage", "Fraud notes", "Advisor desk"]
prv = ["Provider A", "Provider B", "Self-hosted"]
cols = [BLUE, ORA, TEAL, PUR]
for side, x0 in ((0, 8), (1, 352)):
    o.append(T(x0 + 160, 16, "Without a gateway" if side == 0 else "With a model gateway", 11, RED if side == 0 else TEAL, "middle", "800"))
    for k, n in enumerate(svc):
        y = 34 + k * 46
        o.append(rbox(x0, y, 92, 32, BG, MUT, 6, 1.1)); o.append(T(x0 + 46, y + 20, n, 9.3, INK, "middle", "700"))
    for k, n in enumerate(prv):
        y = 52 + k * 58
        o.append(rbox(x0 + 228, y, 92, 32, LBL, BLUE, 6, 1.1)); o.append(T(x0 + 274, y + 20, n, 9.3, BLUE, "middle", "700"))
    if side == 0:
        for i in range(4):
            for j in range(3):
                o.append(f'<line x1="{x0 + 93}" y1="{50 + i * 46}" x2="{x0 + 227}" y2="{68 + j * 58}" stroke="{cols[i]}" stroke-width="1.2" stroke-opacity="0.75"/>')
        o.append(T(x0 + 160, 232, "12 integrations · 4 copies of retry logic", 9.5, RED, "middle", "700"))
        o.append(T(x0 + 160, 246, "API keys in every service · no total cost view", 9.5, RED, "middle", "700"))
    else:
        o.append(rbox(x0 + 130, 34, 64, 170, TEAL, TEAL, 8)); lines(o, x0 + 162, 108, ["Model", "gateway"], 10, "white", weight="800", lh=14)
        for i in range(4):
            o.append(arrow(x0 + 93, 50 + i * 46, x0 + 128, 50 + i * 46, "mt", TEAL, 1.3))
        for j in range(3):
            o.append(arrow(x0 + 195, 68 + j * 58, x0 + 226, 68 + j * 58, "mb", BLUE, 1.3))
        o.append(T(x0 + 160, 232, "7 integrations · retries, keys and metering", 9.5, TEAL, "middle", "700"))
        o.append(T(x0 + 160, 246, "in one place · swap providers by configuration", 9.5, TEAL, "middle", "700"))
o.append(f'<line x1="340" y1="10" x2="340" y2="250" stroke="{LBL}" stroke-width="2"/>')
R['SPAGHETTI'] = "\n    ".join(o)

# ================= GATEWAY (2.2) =================
o = [DEF]
o.append(rbox(4, 62, 50, 40, BG, MUT, 6, 1.1)); lines(o, 29, 79, ["App", "code"], 9.3, INK, weight="700", lh=12)
o.append(rbox(64, 14, 470, 172, "white", TEAL, 10, 1.8)); o.append(T(299, 32, "Model gateway (a library in each app, or a shared service)", 10.5, TEAL, "middle", "800"))
o.append(arrow(55, 82, 72, 82, "mt", TEAL, 1.5))
stages = [("Access", ["who is calling?", "quota, budget"], BLUE, LBL), ("Cache", ["seen this", "before?"], PUR, PSOFT),
          ("Router", ["which model", "for this task?"], ORA, OSOFT), ("Resilience", ["timeout, retry,", "circuit breaker"], RED, "#fdecec"),
          ("Adapter", ["translate to the", "provider's API"], TEAL, TSOFT)]
w, g, x = 82, 9, 74
for i, (n, sub, c, fill) in enumerate(stages):
    xi = x + i * (w + g)
    o.append(rbox(xi, 50, w, 64, fill, c, 7, 1.3)); o.append(T(xi + w / 2, 70, n, 10.2, c, "middle", "800"))
    lines(o, xi + w / 2, 86, sub, 8.6, MUT, lh=11)
    if i < 4: o.append(arrow(xi + w + 1, 82, xi + w + g - 1, 82, "ma", MUT, 1.3))
o.append(rbox(74, 128, 446, 44, BG, MUT, 7, 1.1, "4 3"))
o.append(T(297, 146, "Metering and logging: model, version, tokens in/out, cost, latency, errors", 9.4, INK, "middle", "700"))
o.append(T(297, 161, "feeds dashboards, budgets and alerts (Module 7)", 8.8, MUT, "middle"))
for j, n in enumerate(("Provider A", "Provider B", "Self-hosted")):
    y = 34 + j * 50
    o.append(rbox(560, y, 112, 34, LBL, BLUE, 6, 1.2)); o.append(T(616, y + 21, n, 9.6, BLUE, "middle", "700"))
    o.append(arrow(520, 82, 557, y + 17, "mb", BLUE, 1.2))
R['GATEWAY'] = "\n    ".join(o)

# ================= ROUTER (2.3) =================
o = [DEF]
o.append(T(170, 14, "(a) Classify, then route", 10.5, INK, "middle", "800"))
o.append(rbox(8, 96, 70, 40, BG, MUT, 6, 1.1)); o.append(T(43, 120, "Question", 9.3, INK, "middle", "700"))
o.append(arrow(79, 116, 96, 116, "ma", MUT, 1.3))
o.append(rbox(98, 90, 82, 52, OSOFT, ORA, 7, 1.4)); lines(o, 139, 110, ["Router", "small model", "or rules"], 8.8, ORA, weight="700", lh=11)
dest = [("Small model", "FAQ, small talk · 70%", ORA, 30), ("Large model", "advice, multi-step · 25%", BLUE, 96), ("Human or specialist", "complaints, fraud · 5%", RED, 162)]
for n, sub, c, y in dest:
    o.append(arrow(181, 116, 208, y + 20, "ma", c, 1.3))
    o.append(rbox(210, y, 124, 40, "white", c, 6, 1.3)); o.append(T(272, y + 17, n, 9.6, c, "middle", "800")); o.append(T(272, y + 31, sub, 8.4, MUT, "middle"))
o.append(f'<line x1="345" y1="8" x2="345" y2="214" stroke="{LBL}" stroke-width="2"/>')
o.append(T(512, 14, "(b) Cascade: try small first, escalate if unsure", 10.5, INK, "middle", "800"))
o.append(rbox(356, 30, 70, 36, BG, MUT, 6, 1.1)); o.append(T(391, 52, "Question", 9.3, INK, "middle", "700"))
o.append(arrow(427, 48, 446, 48, "ma", MUT, 1.3))
o.append(rbox(448, 30, 92, 36, OSOFT, ORA, 6, 1.3)); o.append(T(494, 52, "Small model", 9.6, ORA, "middle", "800"))
o.append(arrow(494, 67, 494, 88, "ma", MUT, 1.3))
o.append(f'<polygon points="494,90 552,118 494,146 436,118" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
lines(o, 494, 115, ["good", "enough?"], 9, INK, weight="700", lh=11)
o.append(arrow(553, 118, 590, 118, "mt", TEAL, 1.4)); o.append(T(571, 112, "yes", 8.8, TEAL, "middle", "700"))
o.append(rbox(592, 100, 80, 36, TSOFT, TEAL, 6, 1.3)); o.append(T(632, 122, "Answer", 9.6, TEAL, "middle", "800"))
o.append(arrow(494, 147, 494, 170, "mr", RED, 1.4)); o.append(T(502, 162, "no", 8.8, RED, "start", "700"))
o.append(rbox(448, 172, 92, 36, LBL, BLUE, 6, 1.3)); o.append(T(494, 194, "Large model", 9.6, BLUE, "middle", "800"))
o.append(f'<path d="M541,190 L632,190 L632,140" fill="none" stroke="{TEAL}" stroke-width="1.4" marker-end="url(#mt)"/>')
o.append(T(380, 110, "checked by a", 8.6, MUT, "middle")); o.append(T(380, 122, "validator or", 8.6, MUT, "middle")); o.append(T(380, 134, "self-score", 8.6, MUT, "middle"))
R['ROUTER'] = "\n    ".join(o)

# ================= BREAKER (2.4) =================
o = [DEF]
st = [("CLOSED", 150, 90, TEAL, TSOFT, ["calls go to the", "provider; failures", "are counted"]),
      ("OPEN", 530, 90, RED, "#fdecec", ["calls fail at once", "and go to the", "fallback"]),
      ("HALF-OPEN", 340, 190, ORA, OSOFT, ["a few trial calls", "test the provider"])]
for n, x, y, c, fill, sub in st:
    o.append(f'<circle cx="{x}" cy="{y}" r="44" fill="{fill}" stroke="{c}" stroke-width="2"/>')
    o.append(T(x, y + 4, n, 10.5, c, "middle", "800"))
lines(o, 96, 80, st[0][5], 9, MUT, "end", lh=12); lines(o, 584, 80, st[1][5], 9, MUT, "start", lh=12); lines(o, 340, 248, st[2][5], 8.8, MUT, lh=11)
o.append(f'<path d="M195,78 Q340,20 485,78" fill="none" stroke="{RED}" stroke-width="1.6" marker-end="url(#mr)"/>')
o.append(T(340, 40, "failure rate above 50% over the last 20 calls", 9.4, RED, "middle", "700"))
o.append(f'<path d="M520,134 Q500,190 386,196" fill="none" stroke="{ORA}" stroke-width="1.6" marker-end="url(#mo)"/>')
o.append(T(505, 200, "after 30 s", 9.4, ORA, "start", "700"))
o.append(f'<path d="M296,190 Q200,190 158,136" fill="none" stroke="{TEAL}" stroke-width="1.6" marker-end="url(#mt)"/>')
o.append(T(200, 204, "trial calls succeed", 9.4, TEAL, "end", "700"))
o.append(f'<path d="M378,168 Q450,120 488,108" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#mr)"/>')
o.append(T(418, 128, "a trial fails", 9.0, RED, "middle", "700"))
R['BREAKER'] = "\n    ".join(o)

# ================= FALLBACK (2.5) =================
o = [DEF]
chain = [("1 · Primary", ["Provider A,", "large model"], BLUE, LBL), ("2 · Retry once", ["same provider,", "after 0.5 s"], BLUE, LBL),
         ("3 · Secondary", ["Provider B,", "similar model"], PUR, PSOFT), ("4 · Smaller model", ["self-hosted,", "shorter answer"], ORA, OSOFT),
         ("5 · Degrade", ["help links and", "\"talk to a person\""], RED, "#fdecec")]
w, g = 112, 25
for i, (n, sub, c, fill) in enumerate(chain):
    x = 6 + i * (w + g)
    o.append(rbox(x, 30, w, 62, fill, c, 8, 1.4)); o.append(T(x + w / 2, 52, n, 10, c, "middle", "800"))
    lines(o, x + w / 2, 68, sub, 8.8, MUT, lh=11)
    if i < 4:
        o.append(arrow(x + w + 1, 61, x + w + g - 1, 61, "mr", RED, 1.4))
o.append(T(340, 16, "each arrow: timeout, rate limit (429), server error (5xx) or circuit open", 9.4, RED, "middle", "700"))
o.append(f'<line x1="6" y1="112" x2="674" y2="112" stroke="{INK}" stroke-width="1"/>')
o.append(T(6, 128, "quality", 9, MUT)); o.append(T(674, 128, "availability", 9, MUT, "end"))
o.append(f'<path d="M6,112 L6,106 M674,112 L674,106" stroke="{INK}"/>')
o.append(T(340, 146, "Each step trades a little quality for staying up. The last step never fails: it needs no model at all.", 9.6, INK, "middle", "700"))
R['FALLBACK'] = "\n    ".join(o)

# ================= AVAIL (2.6) =================
o = [DEF]
bars = [("One provider, 99.5% a month", (1 - a1) * MIN, RED), ("One provider, 99.9% a month", (1 - a2) * MIN, ORA), ("Two independent providers, 99.5% each", (1 - both) * MIN, TEAL)]
x0, W = 250, 380; mx = 220
for v in range(0, 221, 60):
    x = x0 + v / mx * W
    o.append(f'<line x1="{f(x)}" y1="10" x2="{f(x)}" y2="126" stroke="#eef0f4"/>'); o.append(T(x, 140, f"{v}", 9, MUT, "middle"))
o.append(T(x0 + W / 2, 156, "minutes of downtime per month", 9.5, INK, "middle", "700"))
for i, (n, v, c) in enumerate(bars):
    y = 18 + i * 36
    o.append(T(x0 - 8, y + 16, n, 9.6, INK, "end", "700"))
    o.append(f'<rect x="{x0}" y="{y}" width="{f(max(v / mx * W, 2))}" height="22" rx="3" fill="{c}" fill-opacity="0.85"/>')
    o.append(T(x0 + max(v / mx * W, 2) + 6, y + 15, f"{v:.0f} min" if v >= 10 else f"{v:.1f} min", 9.6, c, "start", "800"))
R['AVAIL'] = "\n    ".join(o)

# ================= SEMCACHE (2.7) =================
o = [DEF]
o.append(rbox(4, 20, 150, 46, BG, MUT, 6, 1.1)); lines(o, 79, 38, ["\"How can I freeze", "my card?\""], 9.2, INK, weight="700", lh=12)
o.append(arrow(155, 43, 176, 43, "ma", MUT, 1.3))
o.append(f'<polygon points="236,14 296,43 236,72 176,43" fill="{BG}" stroke="{INK}" stroke-width="1.2"/>')
lines(o, 236, 39, ["personal or", "account data?"], 8.6, INK, weight="700", lh=11)
o.append(arrow(236, 73, 236, 178, "mr", RED, 1.3)); o.append(T(242, 128, "yes: never cache", 8.8, RED, "start", "700"))
o.append(arrow(297, 43, 318, 43, "mt", TEAL, 1.3)); o.append(T(307, 36, "no", 8.6, TEAL, "middle", "700"))
o.append(rbox(320, 22, 96, 42, TSOFT, TEAL, 6, 1.3)); lines(o, 368, 39, ["embed and", "search cache"], 9, TEAL, weight="700", lh=12)
o.append(arrow(417, 43, 440, 43, "mt", TEAL, 1.3))
o.append(rbox(442, 8, 232, 72, "white", PUR, 6, 1.2))
o.append(T(452, 24, "nearest cached question:", 8.8, MUT))
o.append(T(452, 40, "\"How do I block my bank card?\"", 9.4, INK, "start", "700"))
o.append(T(452, 58, f"similarity 0.95 ≥ threshold {TH:.2f}", 9.4, PUR, "start", "800"))
o.append(T(452, 72, "→ hit: return the stored answer", 8.8, PUR, "start", "700"))
o.append(arrow(558, 81, 558, 108, "mp", PUR, 1.3))
o.append(rbox(470, 110, 176, 40, PSOFT, PUR, 6, 1.3)); lines(o, 558, 126, ["HIT: answer in ~40 ms", "no model call, no token cost"], 8.8, PUR, weight="700", lh=12)
o.append(f'<path d="M368,65 L368,128 L330,128" fill="none" stroke="{BLUE}" stroke-width="1.3" marker-end="url(#mb)"/>')
o.append(T(374, 100, "miss (below", 8.6, BLUE, "start", "700")); o.append(T(374, 111, "threshold)", 8.6, BLUE, "start", "700"))
o.append(rbox(250, 110, 78, 36, LBL, BLUE, 6, 1.2)); o.append(T(289, 132, "call model", 9.2, BLUE, "middle", "800"))
o.append(arrow(289, 147, 289, 176, "mb", BLUE, 1.3))
o.append(rbox(250, 178, 200, 36, LBL, BLUE, 6, 1.2)); lines(o, 350, 193, ["store question, embedding, answer", "with an expiry date (TTL)"], 8.6, BLUE, weight="700", lh=11)
o.append(rbox(80, 180, 156, 34, "#fdecec", RED, 6, 1.2)); lines(o, 158, 194, ["call model with the", "customer's own data"], 8.6, RED, weight="700", lh=11)
R['SEMCACHE'] = "\n    ".join(o)

# ================= THRESH (2.8) =================
o = [DEF]
ox, oy, W, H = 70, 14, 420, 170
xs = lambda t: ox + (t - 0.80) / 0.20 * W
ys = lambda v: oy + H - v / 0.50 * H
o.append(f'<rect x="{f(xs(0.91))}" y="{oy}" width="{f(xs(0.94) - xs(0.91))}" height="{H}" fill="{TSOFT}"/>')
o.append(T((xs(0.91) + xs(0.94)) / 2, oy + 12, "sweet spot", 8.8, TEAL, "middle", "800"))
for v in (0, 0.1, 0.2, 0.3, 0.4, 0.5):
    y = ys(v); o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox + W}" y2="{f(y)}" stroke="#eef0f4"/>'); o.append(T(ox - 6, y + 3.5, f"{v:.0%}", 9, MUT, "end"))
for t in (0.80, 0.85, 0.90, 0.95, 1.00):
    o.append(T(xs(t), oy + H + 14, f"{t:.2f}", 9, MUT, "middle"))
o.append(f'<line x1="{ox}" y1="{oy + H}" x2="{ox + W}" y2="{oy + H}" stroke="{INK}"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy + H}" stroke="{INK}"/>')
o.append(T(ox + W / 2, oy + H + 30, "similarity threshold", 9.5, INK, "middle", "700"))
o.append(T(ox - 46, oy + H / 2, "share of cacheable questions", 9.2, INK, "middle", "700", f' transform="rotate(-90 {ox - 46} {oy + H / 2})"'))
for fn, c in ((hit, PUR), (wrong, RED)):
    pts = " ".join(f"{f(xs(0.80 + k * 0.002))},{f(ys(fn(0.80 + k * 0.002)))}" for k in range(101))
    o.append(f'<polyline points="{pts}" fill="none" stroke="{c}" stroke-width="2.4"/>')
o.append(f'<line x1="510" y1="50" x2="532" y2="50" stroke="{PUR}" stroke-width="2.4"/>'); o.append(T(538, 54, "cache hits", 9.8, PUR, "start", "800"))
o.append(T(538, 67, "(saved model calls)", 8.8, MUT))
o.append(f'<line x1="510" y1="92" x2="532" y2="92" stroke="{RED}" stroke-width="2.4"/>'); o.append(T(538, 96, "wrong hits", 9.8, RED, "start", "800"))
o.append(T(538, 109, "(answer to a different", 8.8, MUT)); o.append(T(538, 121, "question served)", 8.8, MUT))
o.append(T(510, 150, "Illustrative curves: measure", 8.8, MUT)); o.append(T(510, 162, "them on your own traffic.", 8.8, MUT))
R['THRESH'] = "\n    ".join(o)

# ================= STRUCT (2.9) =================
o = [DEF]
st = [("Prompt", ["instructions +", "JSON schema"], INK, BG, 6), ("Model", ["generates", "JSON text"], BLUE, LBL, 136), ("Parse", ["text → JSON", "object"], TEAL, TSOFT, 266),
      ("Validate", ["schema + business", "rules"], TEAL, TSOFT, 396), ("Typed object", ["e.g. a Java record", "for the app"], GRN, "#e7f6ec", 552)]
for n, sub, c, fill, x in st:
    w = 120 if n != "Typed object" else 122
    o.append(rbox(x, 40, w, 54, fill, c, 7, 1.4)); o.append(T(x + w / 2, 60, n, 10.2, c, "middle", "800")); lines(o, x + w / 2, 76, sub, 8.6, MUT, lh=11)
for x1, x2 in ((127, 134), (257, 264), (387, 394)):
    o.append(arrow(x1, 67, x2, 67, "ma", MUT, 1.3))
o.append(arrow(517, 67, 550, 67, "mt", GRN, 1.5)); o.append(T(533, 60, "ok", 8.8, GRN, "middle", "700"))
o.append(f'<path d="M326,95 L326,140 L196,140 L196,97" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#mr)"/>')
o.append(f'<path d="M456,95 L456,140 L326,140" fill="none" stroke="{RED}" stroke-width="1.4" stroke-dasharray="4 3"/>')
o.append(rbox(206, 126, 112, 28, "#fdecec", RED, 6, 1.1)); o.append(T(262, 144, "repair: send error back", 8.6, RED, "middle", "700"))
o.append(T(400, 156, "invalid? at most 2 repair attempts", 8.8, RED, "start", "700"))
o.append(arrow(456, 160, 456, 182, "mr", RED, 1.3))
o.append(rbox(370, 184, 172, 30, "#fdecec", RED, 6, 1.1)); o.append(T(456, 203, "still invalid: safe fallback", 9, RED, "middle", "800"))
o.append(T(6, 20, "Providers can enforce the schema while generating (\"structured outputs\"); validation is still your job.", 9.2, MUT))
R['STRUCT'] = "\n    ".join(o)

# ================= BANCORA (2.10) =================
o = [DEF]
o.append(rbox(4, 8, 120, 34, BG, MUT, 6, 1.1)); o.append(T(64, 29, "Nova in the app", 9.4, INK, "middle", "700"))
o.append(rbox(4, 52, 120, 34, BG, MUT, 6, 1.1)); o.append(T(64, 73, "Web and advisors", 9.4, INK, "middle", "700"))
o.append(arrow(125, 25, 148, 46, "ma", MUT, 1.2)); o.append(arrow(125, 69, 148, 52, "ma", MUT, 1.2))
o.append(rbox(150, 26, 112, 44, TSOFT, TEAL, 7, 1.4)); lines(o, 206, 44, ["Chat service", "(orchestration)"], 9.4, TEAL, weight="800", lh=12)
o.append(arrow(263, 48, 284, 48, "mt", TEAL, 1.4))
o.append(rbox(286, 8, 248, 246, "white", TEAL, 10, 1.8)); o.append(T(410, 26, "Bancora model gateway", 10.5, TEAL, "middle", "800"))
inner = [("Scope guard", "personal data? skip the cache", RED), ("Semantic cache", f"Redis, threshold {TH:.2f}, TTL 24 h", PUR),
         ("Router", "small model labels the intent", ORA), ("Resilience", "2 s TTFT timeout, 1 retry, breaker", RED),
         ("Structured output", "schema check + 2 repairs", TEAL), ("Adapters + metering", "tokens and $ per team", BLUE)]
for k, (n, sub, c) in enumerate(inner):
    y = 36 + k * 36
    o.append(rbox(298, y, 224, 30, "white", c, 6, 1.1)); o.append(T(308, y + 13, n, 9.4, c, "start", "800")); o.append(T(308, y + 25, sub, 8.4, MUT))
prov = [("Provider A · EU region", "large + small models", BLUE, 14), ("Provider B · EU region", "large model (fallback)", PUR, 90), ("Self-hosted · Bancora DC", "small open model", ORA, 166)]
for n, sub, c, y in prov:
    o.append(rbox(552, y, 124, 56, LBL if c == BLUE else (PSOFT if c == PUR else OSOFT), c, 7, 1.3))
    o.append(T(614, y + 22, n.split(" · ")[0], 9.6, c, "middle", "800")); o.append(T(614, y + 35, n.split(" · ")[1], 8.6, c, "middle", "700")); o.append(T(614, y + 48, sub, 8.4, MUT, "middle"))
    o.append(arrow(535, 131, 549, y + 28, "ma", c, 1.2))
o.append(rbox(4, 120, 258, 134, BG, MUT, 8, 1.1, "4 3"))
o.append(T(14, 140, "Targets (from the requirements)", 9.6, INK, "start", "800"))
tg = ["availability of answers ≥ 99.9% a month", "first token < 1.5 s (p95)", "model spend < $6,000 a month", "customer data processed in the EU only", "every answer card is valid JSON", "no cached answer contains personal data"]
for k, t in enumerate(tg):
    o.append(T(14, 158 + k * 15, "✓ " + t, 8.9, INK))
R['BANCORA'] = "\n    ".join(o)


# ================= v2 additions =================
# ---------- capacity ----------
PEAK = 0.12; TOK = IN + OUT
peak_h = REQ_DAY * PEAK; rpm = peak_h / 60; tpm = rpm * TOK
rpm_L = rpm * 0.30; tpm_L = rpm_L * TOK
SPIKE = 5; LIMIT_L = 200000
lam = rpm / 60; Wsys = 4.5
R.update(dict(PEAKH=f"{peak_h:,.0f}", RPM=f"{rpm:,.0f}", TPM=f"{tpm:,.0f}", RPML=f"{rpm_L:,.0f}", TPML=f"{tpm_L:,.0f}",
              SPIKETPM=f"{tpm_L * SPIKE:,.0f}", LIMITL=f"{LIMIT_L:,}", OVER=f"{tpm_L * SPIKE / LIMIT_L - 1:.0%}",
              LAM=f"{lam:.0f}", LCONC=f"{lam * Wsys:.0f}", LSPIKE=f"{lam * Wsys * SPIKE:.0f}"))
# ---------- batch ----------
NB, BI, BO = 20000, 800, 50
cb = BI * PL[0] / 1e6 + BO * PL[1] / 1e6
R.update(dict(BN=f"{NB:,}", BCOST=f"{cb:.5f}", BNIGHT=f"{NB * cb:,.2f}", BBATCH=f"{NB * cb / 2:,.2f}",
              BMONTH=f"{NB * cb * 30:,.0f}", BMONTHB=f"{NB * cb * 15:,.0f}"))

# ---------- UBER (Fig 2.3) ----------
o = [DEF]
o.append(T(340, 14, "Based on Uber's engineering blog, July 2024", 9, MUT, "middle"))
o.append(rbox(6, 60, 120, 76, BG, MUT, 7, 1.1)); lines(o, 66, 84, ["~30 teams,", "60+ use cases", "(Go, Java, Python)"], 9.2, INK, weight="700", lh=14)
o.append(arrow(127, 98, 150, 98, "mt", TEAL, 1.4)); o.append(T(138, 90, "", 8))
o.append(rbox(152, 26, 340, 150, "white", TEAL, 10, 1.8)); o.append(T(322, 44, "GenAI Gateway (one Go service, OpenAI-style API)", 10, TEAL, "middle", "800"))
inner = [("Authentication + authorisation", BLUE, LBL), ("PII redactor (and un-redaction on return)", RED, "#fdecec"), ("Metrics, alerts, budgets", ORA, OSOFT), ("Audit logs: cost, security, quality", PUR, PSOFT)]
for k, (n, c, fill) in enumerate(inner):
    o.append(rbox(166, 54 + k * 29, 312, 24, fill, c, 6, 1.1)); o.append(T(322, 70 + k * 29, n, 9.4, c, "middle", "700"))
for j, n in enumerate(("OpenAI", "Google Vertex AI", "Uber-hosted models")):
    y = 34 + j * 50
    o.append(rbox(530, y, 144, 34, LBL, BLUE, 6, 1.2)); o.append(T(602, y + 21, n, 9.6, BLUE, "middle", "700"))
    o.append(arrow(493, 100, 527, y + 17, "mb", BLUE, 1.2))
o.append(T(340, 196, "Reported scale: about 16 million queries a month, peaks of 25 queries per second", 9.6, INK, "middle", "800"))
R['UBER'] = "\n    ".join(o)

# ---------- ADMIT (Fig 2.8) ----------
o = [DEF]
o.append(rbox(4, 76, 84, 40, BG, MUT, 6, 1.1)); lines(o, 46, 92, ["incoming", "requests"], 9.2, INK, weight="700", lh=12)
o.append(arrow(89, 96, 112, 96, "ma", MUT, 1.4))
o.append(rbox(114, 70, 96, 52, OSOFT, ORA, 7, 1.3)); lines(o, 162, 90, ["classify", "priority"], 9.6, ORA, weight="800", lh=13)
pr = [("critical", "blocked card, fraud", RED, "#fdecec", 14, "always admitted"), ("normal", "questions, forms", BLUE, LBL, 76, "if tokens are left"),
      ("deferrable", "summaries, e-mails", TEAL, TSOFT, 138, "queued for later")]
for n, sub, c, fill, y, rule in pr:
    o.append(arrow(211, 96, 246, y + 22, "ma", c, 1.3))
    o.append(rbox(248, y, 120, 44, fill, c, 6, 1.3)); o.append(T(308, y + 18, n, 9.8, c, "middle", "800")); o.append(T(308, y + 33, sub, 8.6, MUT, "middle"))
    o.append(T(378, y + 26, rule, 8.8, c, "start", "700"))
o.append(rbox(478, 56, 92, 80, "white", INK, 8, 1.4)); lines(o, 524, 82, ["token", "bucket", "(TPM limit)"], 9.4, INK, weight="800", lh=13)
for y in (36, 98):
    o.append(arrow(458, y, 476, 96, "ma", MUT, 1.2))
o.append(f'<path d="M308,183 L308,196 L524,196 L524,139" fill="none" stroke="{TEAL}" stroke-width="1.2" stroke-dasharray="4 3" marker-end="url(#mt)"/>')
o.append(T(416, 208, "the queue drains when load drops", 8.6, TEAL, "middle", "700"))
o.append(arrow(571, 96, 596, 96, "mb", BLUE, 1.4))
o.append(rbox(598, 76, 78, 40, LBL, BLUE, 6, 1.2)); o.append(T(637, 100, "provider", 9.6, BLUE, "middle", "800"))
o.append(T(637, 134, "over the limit:", 8.6, RED, "middle", "700")); o.append(T(637, 146, "serve from cache", 8.6, RED, "middle", "700")); o.append(T(637, 158, "or degraded mode", 8.6, RED, "middle", "700"))
R['ADMIT'] = "\n    ".join(o)

# ---------- MODES (Fig 2.9) ----------
o = [DEF]
ox, W = 150, 520; sc = W / 8.0
for v in range(0, 9):
    x = ox + v * sc; o.append(f'<line x1="{f(x)}" y1="16" x2="{f(x)}" y2="150" stroke="#eef0f4"/>'); o.append(T(x, 164, f"{v} s", 9, MUT, "middle"))
rows = [("Blocking call", BLUE), ("Streaming", TEAL), ("Batch job", PUR)]
for i, (n, c) in enumerate(rows):
    y = 26 + i * 44
    o.append(T(ox - 10, y + 15, n, 10, c, "end", "800"))
# blocking: wait 0..4.7 then whole answer appears
o.append(f'<rect x="{ox}" y="26" width="{f(4.7 * sc)}" height="20" rx="3" fill="{BLUE}" fill-opacity="0.18" stroke="{BLUE}"/>')
o.append(T(ox + 2.35 * sc, 40, "user sees nothing", 9, BLUE, "middle", "700"))
o.append(f'<rect x="{f(ox + 4.7 * sc)}" y="26" width="16" height="20" rx="3" fill="{BLUE}"/>'); o.append(T(ox + 4.7 * sc + 22, 40, "whole answer", 9, BLUE, "start", "700"))
# streaming
o.append(f'<rect x="{ox}" y="70" width="{f(0.62 * sc)}" height="20" rx="3" fill="{TEAL}" fill-opacity="0.18" stroke="{TEAL}"/>')
for k in range(24):
    x = ox + (0.62 + k * 0.17) * sc
    o.append(f'<rect x="{f(x)}" y="70" width="{f(0.12 * sc)}" height="20" rx="1.5" fill="{TEAL}" fill-opacity="{0.5 + 0.02 * k:.2f}"/>')
o.append(T(ox + 4.9 * sc, 84, "words appear as they are generated", 9, TEAL, "start", "700"))
# batch
o.append(f'<rect x="{ox}" y="114" width="{W}" height="20" rx="3" fill="{PUR}" fill-opacity="0.12" stroke="{PUR}" stroke-dasharray="4 3"/>')
o.append(T(ox + W / 2, 128, "submitted now, results within hours (up to 24 h) · about half the price", 9.2, PUR, "middle", "700"))
R['MODES'] = "\n    ".join(o)

# ---------- BAKEOFF (Fig 2.13) ----------
cands = [("A · large hosted", BLUE, 97.0, 2.4, 6.60), ("B · small hosted", ORA, 95.5, 0.9, 0.55), ("C · open, self-hosted", TEAL, 93.0, 1.3, 0.40)]
R.update(dict(BA=f"{cands[0][2]:.1f}", BB=f"{cands[1][2]:.1f}", BC=f"{cands[2][2]:.1f}"))
o = [DEF]
panels = [("Field accuracy (%)", 2, 90, 100, 95, "gate ≥ 95%", lambda v: f"{v:.1f}%"), ("p95 latency (s)", 3, 0, 3, 2.0, "limit ≤ 2 s", lambda v: f"{v:.1f} s"), ("Cost per 1,000 forms ($)", 4, 0, 7, None, "", lambda v: f"${v:.2f}")]
for pi, (title, idx, lo, hi, gate, glab, fmt) in enumerate(panels):
    x0 = 10 + pi * 226; w = 206; y0, h = 30, 130
    o.append(T(x0 + w / 2, 16, title, 10, INK, "middle", "800"))
    o.append(f'<line x1="{x0}" y1="{y0 + h}" x2="{x0 + w}" y2="{y0 + h}" stroke="{INK}"/>')
    for k, c in enumerate(cands):
        v = c[idx]; bh = (v - lo) / (hi - lo) * h; bx = x0 + 18 + k * 62
        o.append(f'<rect x="{f(bx)}" y="{f(y0 + h - bh)}" width="44" height="{f(bh)}" fill="{c[1]}" fill-opacity="0.85"/>')
        o.append(T(bx + 22, y0 + h - bh - 5, fmt(v), 9.2, INK, "middle", "800"))
        o.append(T(bx + 22, y0 + h + 14, c[0].split(" · ")[0], 10, c[1], "middle", "800"))
    if gate is not None:
        gy = y0 + h - (gate - lo) / (hi - lo) * h
        o.append(f'<line x1="{x0}" y1="{f(gy)}" x2="{x0 + w}" y2="{f(gy)}" stroke="{RED}" stroke-width="1.4" stroke-dasharray="5 3"/>')
        o.append(T(x0 + w, gy - 4, glab, 8.8, RED, "end", "700"))
    if pi == 0:
        o.append(T(x0, y0 + h + 30, "(axis starts at 90%)", 8.4, MUT))
for k, c in enumerate(cands):
    o.append(f'<rect x="{180 + k * 160}" y="196" width="12" height="12" fill="{c[1]}" fill-opacity="0.85"/>'); o.append(T(198 + k * 160, 206, c[0], 9.4, INK, "start", "700"))
R['BAKEOFF'] = "\n    ".join(o)

for k, v in R.items():
    s = s.replace("{{" + k + "}}", v)
left = [p for p in s.split("{{")[1:]]
if left:
    raise SystemExit("unfilled placeholders: " + ", ".join(p.split("}}")[0] for p in left))
open(out, "w").write(s)
print("wrote", out)

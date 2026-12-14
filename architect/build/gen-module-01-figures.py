# Generates the SVG figures and worked numbers of Architect Module 1 and fills
# the {{PLACEHOLDERS}} in module-01.src.html.
# Usage: python3 architect/build/gen-module-01-figures.py <src.html> <out.html>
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

# ---------- COVERART: stacked architecture layers ----------
o = []
for i, (lbl, y) in enumerate((("models", 175), ("knowledge · tools · memory", 120), ("orchestration", 65), ("experience", 10))):
    x = 40 + i * 18
    o.append(f'<path d="M{x},{y + 40} L{x + 160},{y} L{x + 330},{y + 40} L{x + 170},{y + 80} Z" fill="rgba(255,255,255,{0.07 + 0.05 * i})" stroke="rgba(255,255,255,0.55)" stroke-width="1.2"/>')
    o.append(f'<text x="{x + 175}" y="{y + 45}" font-size="9" fill="rgba(255,255,255,0.8)" text-anchor="middle" letter-spacing="2">{lbl.upper()}</text>')
for (x1, y1, x2, y2) in ((150, 70, 170, 125), (260, 80, 240, 135), (200, 130, 190, 185), (300, 140, 280, 190)):
    o.append(f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="#fdba74" stroke-width="1.6" stroke-dasharray="4 3"/>')
    o.append(f'<circle cx="{x2}" cy="{y2}" r="3.5" fill="#fdba74"/>')
R['COVERART'] = "\n    ".join(o)

# ---------- SKILLS (Fig 1.1) ----------
o = [DEF]
cx, cy = 340, 135
o.append(f'<polygon points="{" ".join(f"{f(cx + 62 * math.cos(math.pi / 6 + k * math.pi / 3))},{f(cy + 62 * math.sin(math.pi / 6 + k * math.pi / 3))}" for k in range(6))}" fill="{TEAL}"/>')
lines(o, cx, cy - 4, ["AI", "architect"], 13, "white", weight="800", lh=16)
skills = [("Software architecture", ["services, APIs, events,", "cloud, C4, ADRs"], BLUE, LBL),
          ("Models and LLMs", ["what models can do,", "prompts, limits, costs"], PUR, PSOFT),
          ("Data and retrieval", ["pipelines, embeddings,", "search, data quality"], TEAL, TSOFT),
          ("Security and governance", ["threats, privacy, law,", "responsible AI"], RED, "#fdecec"),
          ("Operations (LLMOps)", ["observability, evaluation,", "deployment, cost"], ORA, OSOFT),
          ("Business and product", ["value, users, risk,", "build or buy"], INK, BG)]
pos = [(30, 20), (30, 100), (30, 180), (480, 20), (480, 100), (480, 180)]
for (t, sub, col, fill), (x, y) in zip(skills, pos):
    o.append(rbox(x, y, 170, 62, fill, col))
    o.append(T(x + 85, y + 22, t, 10.5, col, "middle", "800"))
    lines(o, x + 85, y + 38, sub, 9, MUT, lh=12)
    ex = x + 170 if x < 300 else x
    o.append(f'<line x1="{ex}" y1="{y + 31}" x2="{cx + (-50 if x < 300 else 50)}" y2="{cy + (y + 31 - cy) * 0.35}" stroke="{col}" stroke-width="1.4" stroke-dasharray="4 3"/>')
R['SKILLS'] = "\n    ".join(o)

# ---------- ICEBERG (Fig 1.2) ----------
o = [DEF]
o.append(f'<rect x="0" y="70" width="680" height="230" fill="#e8f1fb"/>')
o.append(f'<line x1="0" y1="70" x2="680" y2="70" stroke="#5b8fd0" stroke-width="1.5"/>')
o.append(T(14, 64, "what people see", 9.5, MUT, "start", "700"))
o.append(T(14, 88, "what you build", 9.5, BLUE, "start", "700"))
o.append(f'<path d="M300,70 L325,22 L345,30 L362,12 L388,70 Z" fill="white" stroke="{BLUE}" stroke-width="1.5"/>')
o.append(T(344, 58, "the model", 10, BLUE, "middle", "800"))
o.append(f'<path d="M300,70 L388,70 L490,105 L545,190 L490,282 L340,295 L170,270 L120,180 L190,100 Z" fill="white" fill-opacity="0.85" stroke="{BLUE}" stroke-width="1.5"/>')
items = ["prompts and context", "data pipelines and retrieval", "tools and integrations", "memory and sessions",
         "guardrails and security", "evaluation and monitoring", "cost and latency control", "UX and human oversight"]
for k, t in enumerate(items):
    o.append(T(262 if k % 2 == 0 else 418, 122 + (k // 2) * 40, t, 9.8, INK, "middle", "700"))
o.append(T(565, 150, "≈ 90% of the work", 11, ORA, "start", "800"))
o.append(T(565, 166, "lives below the", 9.5, MUT))
o.append(T(565, 179, "waterline", 9.5, MUT))
o.append(T(410, 30, "≈ 10%", 11, ORA, "start", "800"))
R['ICEBERG'] = "\n    ".join(o)

# ---------- REFARCH (Fig 1.3) ----------
o = [DEF]
# clients
for i, t in enumerate(("Web app", "Mobile app", "Chat (Teams, Slack)", "Other services")):
    x = 20 + i * 132
    o.append(rbox(x, 8, 122, 32, BG, MUT, 6, 1.2)); o.append(T(x + 61, 28, t, 9.8, INK, "middle", "700"))
o.append(T(20, 4, "", 1))
for i in range(4):
    o.append(arrow(81 + i * 132, 41, 81 + i * 132, 58, "ma", MUT, 1.3))
o.append(rbox(20, 60, 518, 34, LBL, BLUE)); o.append(T(279, 75, "1 · API and gateway", 10.5, BLUE, "middle", "800"))
o.append(T(279, 88, "authentication, rate limits, quotas, request routing", 8.8, MUT, "middle"))
o.append(arrow(279, 95, 279, 113, "mb", BLUE, 1.5))
# orchestration
o.append(rbox(150, 115, 258, 96, TSOFT, TEAL, 8, 2)); o.append(T(279, 134, "2 · Orchestration", 11, TEAL, "middle", "800"))
lines(o, 279, 152, ["prompt templates · context assembly", "workflow or agent loop", "parse, validate and format the answer"], 9, INK, lh=13)
# memory, tools
o.append(rbox(20, 115, 116, 96, PSOFT, PUR)); o.append(T(78, 140, "3 · Memory", 10.5, PUR, "middle", "800"))
lines(o, 78, 158, ["conversation", "history, user", "profile, state"], 9, MUT, lh=12)
o.append(rbox(422, 115, 116, 96, OSOFT, ORA)); o.append(T(480, 140, "4 · Tools", 10.5, ORA, "middle", "800"))
lines(o, 480, 158, ["business APIs,", "actions, MCP", "servers"], 9, MUT, lh=12)
o.append(f'<line x1="137" y1="163" x2="148" y2="163" stroke="{PUR}" stroke-width="1.5" marker-end="url(#mp)" marker-start="url(#mp)"/>')
o.append(f'<line x1="410" y1="163" x2="420" y2="163" stroke="{ORA}" stroke-width="1.5" marker-end="url(#mo)"/>')
# model + knowledge
o.append(arrow(215, 212, 160, 232, "mb", BLUE, 1.5)); o.append(arrow(345, 212, 400, 232, "mt", TEAL, 1.5))
o.append(rbox(20, 234, 262, 78, LBL, BLUE)); o.append(T(151, 252, "5 · Model layer", 10.5, BLUE, "middle", "800"))
o.append(T(151, 266, "model gateway: routing, fallback, cache", 8.8, MUT, "middle"))
for i, t in enumerate(("large LLM", "small LLM", "embeddings")):
    x = 32 + i * 82
    o.append(rbox(x, 276, 74, 26, "white", BLUE, 13, 1.1)); o.append(T(x + 37, 293, t, 8.8, BLUE, "middle", "700"))
o.append(rbox(296, 234, 242, 78, TSOFT, TEAL)); o.append(T(417, 252, "6 · Knowledge layer", 10.5, TEAL, "middle", "800"))
o.append(rbox(308, 266, 100, 36, "white", TEAL, 6, 1.1)); lines(o, 358, 281, ["ingestion", "pipeline"], 8.8, TEAL, weight="700", lh=11)
o.append(arrow(409, 284, 424, 284, "mt", TEAL, 1.3))
o.append(rbox(426, 266, 100, 36, "white", TEAL, 6, 1.1)); lines(o, 476, 281, ["vector store", "+ search index"], 8.8, TEAL, weight="700", lh=11)
# data sources
o.append(rbox(20, 330, 518, 30, BG, MUT, 6, 1.1, "4 3"))
o.append(T(279, 349, "Enterprise data: documents, wikis, databases, tickets, CRM, logs", 9.5, INK, "middle", "700"))
o.append(arrow(358, 329, 358, 304, "mt", TEAL, 1.3)); o.append(arrow(495, 329, 495, 214, "mo", ORA, 1.3, "4 3"))
# cross-cutting
o.append(rbox(556, 60, 112, 300, "#fdecec", RED, 8, 1.5)); o.append(T(612, 80, "7 · Cross-cutting", 10, RED, "middle", "800"))
for i, (t, sub) in enumerate((("Guardrails", "input and output"), ("Security", "secrets, access"), ("Observability", "traces, tokens"), ("Evaluation", "quality tests"), ("Governance", "policy, audit"))):
    y = 92 + i * 52
    o.append(rbox(566, y, 92, 44, "white", RED, 6, 1.1)); o.append(T(612, y + 19, t, 9.6, RED, "middle", "800")); o.append(T(612, y + 33, sub, 8.6, MUT, "middle"))
R['REFARCH'] = "\n    ".join(o)

# ---------- LATENCY (Fig 1.4) ----------
steps = [("Authenticate + input guardrail", 30, RED), ("Load conversation memory", 15, PUR),
         ("Embed question + search", 120, TEAL), ("Assemble prompt", 5, TEAL),
         ("Model: time to first token", 450, BLUE)]
gen_tokens, tok_s = 250, 60
gen_ms = round(gen_tokens / tok_s * 1000)
steps += [(f"Model: generate {gen_tokens} tokens at {tok_s}/s", gen_ms, BLUE), ("Output guardrail", 40, RED)]
t0 = 0; rows = []
for n, d, c in steps:
    rows.append((n, t0, d, c)); t0 += d
TOTAL = t0
FIRST = sum(d for _, d, _ in steps[:5])
R['LAT_TOTAL'] = f"{TOTAL:,}"; R['LAT_FIRST'] = f"{FIRST:,}"; R['GEN_MS'] = f"{gen_ms:,}"
R['LAT_GENPCT'] = f"{gen_ms / TOTAL:.0%}".replace('%', '&#8239;%')
o = [DEF]
x0, x1 = 230, 660; scale = (x1 - x0) / 5000
for ms in range(0, 5001, 1000):
    x = x0 + ms * scale
    o.append(f'<line x1="{f(x)}" y1="14" x2="{f(x)}" y2="{20 + len(rows) * 26}" stroke="#e5e7eb"/>')
    o.append(T(x, 10, f"{ms / 1000:.0f} s", 9, MUT, "middle"))
for i, (n, st, d, c) in enumerate(rows):
    y = 22 + i * 26
    o.append(T(x0 - 8, y + 13, n, 9.4, INK, "end"))
    o.append(f'<rect x="{f(x0 + st * scale)}" y="{y}" width="{f(max(d * scale, 2))}" height="18" rx="3" fill="{c}" fill-opacity="0.85"/>')
    lab = f"{d:,} ms"
    if d * scale > 60:
        o.append(T(x0 + st * scale + d * scale / 2, y + 13, lab, 9, "white", "middle", "700"))
    else:
        o.append(T(x0 + (st + d) * scale + 4, y + 13, lab, 9, MUT))
yb = 22 + len(rows) * 26
xf = x0 + FIRST * scale; xt = x0 + TOTAL * scale
o.append(f'<line x1="{f(xf)}" y1="14" x2="{f(xf)}" y2="{yb + 8}" stroke="{ORA}" stroke-width="1.6" stroke-dasharray="4 3"/>')
o.append(T(xf + 4, yb + 20, f"first words on screen ({FIRST:,} ms) with streaming", 9.4, ORA, "start", "800"))
o.append(f'<line x1="{f(xt)}" y1="14" x2="{f(xt)}" y2="{yb + 8}" stroke="{INK}" stroke-width="1.6" stroke-dasharray="4 3"/>')
o.append(T(xt - 4, yb + 36, f"complete answer ({TOTAL:,} ms)", 9.4, INK, "end", "800"))
R['LATENCY'] = "\n    ".join(o)

# ---------- RADAR (Fig 1.5) ----------
axes = ["Answer quality", "Speed", "Low cost", "Data control", "Easy to run"]
opts = [("Large hosted model", [5, 2, 1, 2, 5], BLUE), ("Small hosted model", [3, 5, 5, 2, 5], ORA), ("Self-hosted open model", [3, 3, 3, 5, 1], TEAL)]
o = [DEF]
cx, cy, rr = 230, 150, 110
pt = lambda k, v: (cx + rr * v / 5 * math.sin(2 * math.pi * k / 5), cy - rr * v / 5 * math.cos(2 * math.pi * k / 5))
for lv in range(1, 6):
    o.append(f'<polygon points="{" ".join(f"{f(pt(k, lv)[0])},{f(pt(k, lv)[1])}" for k in range(5))}" fill="none" stroke="#e5e7eb"/>')
for k, a in enumerate(axes):
    x, y = pt(k, 5); o.append(f'<line x1="{cx}" y1="{cy}" x2="{f(x)}" y2="{f(y)}" stroke="#e5e7eb"/>')
    lx, ly = pt(k, 6.0)
    anc = "middle" if abs(lx - cx) < 10 else ("start" if lx > cx else "end")
    o.append(T(lx, ly + 4, a, 10, INK, anc, "700"))
for n, v, c in opts:
    o.append(f'<polygon points="{" ".join(f"{f(pt(k, x)[0])},{f(pt(k, x)[1])}" for k, x in enumerate(v))}" fill="{c}" fill-opacity="0.12" stroke="{c}" stroke-width="2"/>')
for i, (n, v, c) in enumerate(opts):
    y = 70 + i * 34
    o.append(f'<rect x="440" y="{y - 10}" width="16" height="12" fill="{c}" fill-opacity="0.6" stroke="{c}"/>')
    o.append(T(464, y, n, 10.5, c, "start", "800"))
o.append(T(440, 190, "Scores 1 (poor) to 5 (best).", 9, MUT))
o.append(T(440, 204, "Illustrative: score your own", 9, MUT))
o.append(T(440, 218, "candidates the same way.", 9, MUT))
R['RADAR'] = "\n    ".join(o)

# ---------- COST (Fig 1.6) + worked numbers ----------
IN, OUT = 1500, 300
PL = (3.00, 15.00); PS = (0.25, 1.25)   # $ per million tokens (input, output), illustrative
cost = lambda p: IN * p[0] / 1e6 + OUT * p[1] / 1e6
cL, cS = cost(PL), cost(PS); SHARE = 0.8; cR = SHARE * cS + (1 - SHARE) * cL; HIT = 0.30
REQ_DAY = 20000; MONTH = REQ_DAY * 30
R.update(dict(IN=f"{IN:,}", OUT=f"{OUT:,}", CL=f"{cL:.4f}", CS=f"{cS:.5f}", CR=f"{cR:.4f}",
              ML=f"{cL * MONTH:,.0f}", MS=f"{cS * MONTH:,.0f}", MR=f"{cR * MONTH:,.0f}", MRC=f"{cR * MONTH * (1 - HIT):,.0f}",
              REQ=f"{REQ_DAY:,}", MONTHREQ=f"{MONTH:,}", SAVE=f"{1 - cR * (1 - HIT) / cL:.0%}"))
o = [DEF]
ox, oy, W, H = 80, 18, 400, 190; maxx, maxy = 100000, 30000
o.append(f'<line x1="{ox}" y1="{oy + H}" x2="{ox + W}" y2="{oy + H}" stroke="{INK}"/><line x1="{ox}" y1="{oy}" x2="{ox}" y2="{oy + H}" stroke="{INK}"/>')
for v in range(0, maxy + 1, 5000):
    y = oy + H - v / maxy * H
    o.append(f'<line x1="{ox}" y1="{f(y)}" x2="{ox + W}" y2="{f(y)}" stroke="#eef0f4"/>'); o.append(T(ox - 6, y + 3.5, f"${v // 1000}k", 9, MUT, "end"))
for v in range(0, maxx + 1, 20000):
    x = ox + v / maxx * W; o.append(T(x, oy + H + 14, f"{v // 1000}k", 9, MUT, "middle"))
o.append(T(ox + W / 2, oy + H + 30, "requests per day", 9.5, INK, "middle", "700"))
o.append(T(ox - 50, oy + H / 2, "cost per month", 9.5, INK, "middle", "700", f' transform="rotate(-90 {ox - 50} {oy + H / 2})"'))
series = [("Large model only", cL, BLUE, None), ("Routed 80% small / 20% large", cR, PUR, None), ("Routed + 30% cache hits", cR * (1 - HIT), PUR, "5 4"), ("Small model only", cS, ORA, None)]
for i, (n, c, col, dash) in enumerate(series):
    mx = min(maxx, maxy / (c * 30))
    x2 = ox + mx / maxx * W; y2 = oy + H - c * 30 * mx / maxy * H
    d = f' stroke-dasharray="{dash}"' if dash else ''
    o.append(f'<line x1="{ox}" y1="{oy + H}" x2="{f(x2)}" y2="{f(y2)}" stroke="{col}" stroke-width="2.4"{d}/>')
    ly = 40 + i * 30
    o.append(f'<line x1="500" y1="{ly - 4}" x2="522" y2="{ly - 4}" stroke="{col}" stroke-width="2.4"{d}/>')
    o.append(T(528, ly, n, 9.6, col, "start", "800"))
    o.append(T(528, ly + 13, f"${c * 1000:.2f} per 1,000 requests", 8.8, MUT))
xr = ox + REQ_DAY / maxx * W
o.append(f'<line x1="{f(xr)}" y1="{oy}" x2="{f(xr)}" y2="{oy + H}" stroke="{ORA}" stroke-dasharray="3 3"/>')
o.append(T(xr + 4, oy + 10, f"{REQ_DAY // 1000}k/day", 9, ORA, "start", "700"))
R['COST'] = "\n    ".join(o)

# ---------- PATTERNMAP (Fig 1.7) ----------
fams = [("Model integration", "Module 2", BLUE, LBL, ["Model gateway", "Model router", "Fallback chain", "Semantic cache", "Structured output"]),
        ("Knowledge", "Module 3", TEAL, TSOFT, ["Basic RAG", "Ingestion pipeline", "Hybrid search", "Re-ranking", "Query rewriting", "GraphRAG"]),
        ("Memory and context", "Module 4", PUR, PSOFT, ["Sliding window", "Summary memory", "Long-term memory", "Context budget"]),
        ("Tools and actions", "Module 5", ORA, OSOFT, ["Function calling", "MCP integration", "Action facade", "Human approval"]),
        ("Agents and workflows", "Module 6", INK, BG, ["Prompt chaining", "Routing", "Parallel fan-out", "Orchestrator–workers", "Evaluator–optimizer", "Multi-agent"]),
        ("Trust and operations", "Module 7", RED, "#fdecec", ["Input/output guardrails", "PII redaction", "LLM-as-judge", "Tracing", "AI gateway", "Shadow and canary"])]
o = [DEF]
cw = 106; gap = 6.8
for i, (t, m, col, fill, pats) in enumerate(fams):
    x = 4 + i * (cw + gap)
    o.append(rbox(x, 4, cw, 42, col, col, 8)); o.append(T(x + cw / 2, 22, t, 9.6, "white", "middle", "800")); o.append(T(x + cw / 2, 37, m, 8.8, "white", "middle"))
    for k, p in enumerate(pats):
        y = 54 + k * 30
        o.append(rbox(x, y, cw, 24, fill, col, 12, 1.1)); o.append(T(x + cw / 2, y + 16, p, 8.8, INK, "middle", "700"))
R['PATTERNMAP'] = "\n    ".join(o)

# ---------- EVOLUTION (Fig 1.8): Orbitel v1 -> v3 ----------
o = [DEF]
cols = [("v1 · Ask", "a chat in front of a model", ["Employee", "Copilot API", "LLM"], [], BLUE),
        ("v2 · Grounded", "answers from Orbitel's own IT docs", ["Employee", "Copilot API", "LLM"], [("IT knowledge base", TEAL, "RAG"), ("Conversation memory", PUR, "memory")], TEAL),
        ("v3 · Acting", "can open tickets and reset access", ["Employee", "Copilot API", "LLM"], [("IT knowledge base", TEAL, "RAG"), ("Conversation memory", PUR, "memory"), ("Ticketing + identity APIs", ORA, "tools, with approval")], ORA)]
for i, (h, sub, chain, extras, col) in enumerate(cols):
    x = 8 + i * 226; w = 212
    o.append(rbox(x, 4, w, 312, "white", col, 10, 1.8))
    o.append(T(x + w / 2, 24, h, 11.5, col, "middle", "800")); o.append(T(x + w / 2, 39, sub, 8.8, MUT, "middle"))
    for k, n in enumerate(chain):
        y = 52 + k * 52
        o.append(rbox(x + 16, y, 92, 32, LBL if n != "Employee" else BG, BLUE if n != "Employee" else MUT, 6, 1.2))
        o.append(T(x + 62, y + 20, n, 9.5, INK, "middle", "700"))
        if k < len(chain) - 1:
            o.append(arrow(x + 62, y + 33, x + 62, y + 50, "mb", BLUE, 1.3))
    for k, (n, c, lab) in enumerate(extras):
        y = 92 + k * 48
        o.append(rbox(x + 122, y, 82, 40, "white", c, 6, 1.2))
        lines(o, x + 163, y + 16, n.split(" ", 1) if len(n) > 14 else [n], 8.6, c, weight="700", lh=11)
        o.append(f'<line x1="{x + 108}" y1="{120}" x2="{x + 121}" y2="{y + 20}" stroke="{c}" stroke-width="1.2" stroke-dasharray="3 2"/>')
    if i == 2:
        o.append(rbox(x + 16, 238, 188, 24, "#fdecec", RED, 6, 1.1)); o.append(T(x + 110, 254, "guardrails · tracing · evaluation", 8.8, RED, "middle", "700"))
    o.append(T(x + w / 2, 280, ["patterns: model gateway,", "patterns: RAG, hybrid search,", "patterns: function calling, MCP,"][i], 8.8, INK, "middle"))
    o.append(T(x + w / 2, 293, ["structured output", "sliding-window memory", "human approval, guardrails"][i], 8.8, INK, "middle"))
    o.append(T(x + w / 2, 308, ["Part 2: Modules 9–10", "Part 2: Modules 11–12", "Part 2: Modules 13–15"][i], 8.8, col, "middle", "800"))
    if i < 2:
        o.append(arrow(x + w + 1, 150, x + w + 13, 150, "ma", MUT, 1.8))
R['EVOLUTION'] = "\n    ".join(o)

# ---------- CONTEXT (Fig 1.9): C4 system context ----------
o = [DEF]
o.append(f'<circle cx="80" cy="60" r="16" fill="{BG}" stroke="{INK}" stroke-width="1.4"/><path d="M52,112 Q80,72 108,112 Z" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
o.append(T(80, 130, "Employee", 10, INK, "middle", "800")); o.append(T(80, 143, "[person]", 8.6, MUT, "middle"))
o.append(f'<circle cx="80" cy="185" r="14" fill="{BG}" stroke="{INK}" stroke-width="1.4"/><path d="M56,231 Q80,197 104,231 Z" fill="{BG}" stroke="{INK}" stroke-width="1.4"/>')
o.append(T(80, 248, "IT support agent", 10, INK, "middle", "800")); o.append(T(80, 261, "[person]", 8.6, MUT, "middle"))
o.append(rbox(240, 105, 190, 80, TEAL, TEAL, 10)); o.append(T(335, 135, "HelpDesk Copilot", 12, "white", "middle", "800"))
lines(o, 335, 152, ["[software system]", "answers IT questions, opens tickets"], 8.8, "#d7f3ee", lh=12)
o.append(arrow(112, 95, 236, 130, "ma", INK, 1.4)); o.append(T(170, 100, "asks questions", 8.8, MUT, "middle"))
o.append(arrow(236, 165, 112, 210, "ma", INK, 1.4)); o.append(T(178, 205, "hands over tickets", 8.8, MUT, "middle"))
ext = [("LLM provider", "[external system]", "text and embeddings", 8), ("Ticketing system", "[existing system]", "create and read tickets", 78),
       ("Identity provider", "[existing system]", "sign-in, MFA resets", 148), ("IT wiki", "[existing system]", "articles, read nightly", 218)]
for n, k, use, y in ext:
    o.append(rbox(520, y, 150, 60, "#e9edf3", MUT, 8, 1.3)); o.append(T(595, y + 20, n, 10, INK, "middle", "800")); o.append(T(595, y + 34, k, 8.6, MUT, "middle"))
    o.append(T(595, y + 49, use, 8.6, TEAL, "middle", "700", ' font-style="italic"'))
    o.append(arrow(432, 145, 517, y + 30, "ma", INK, 1.2))
R['CONTEXT'] = "\n    ".join(o)


# ================= v2 additions: foundations =================
# ---------- nines ----------
MINS = 30 * 24 * 60
def dur(m):
    return f"{m / 60:.1f} hours ({m:,.0f} minutes)" if m >= 60 else f"{m:.1f} minutes"
R.update(dict(N99=dur(0.01 * MINS), N995=dur(0.005 * MINS), N999=dur(0.001 * MINS), N9999=dur(0.0001 * MINS)))
ser = 0.999 ** 3
R['SERIAL'] = f"{ser * 100:.1f}%"; R['SERIALMIN'] = f"{(1 - ser) * MINS:.0f}"

# ---------- percentiles ----------
times = [1.1, 1.2, 1.2, 1.3, 1.3, 1.4, 1.4, 1.5, 1.5, 1.6, 1.6, 1.7, 1.8, 1.9, 2.0, 2.2, 2.5, 3.1, 4.8, 9.6]
rank = lambda p: sorted(times)[math.ceil(p * len(times)) - 1]
P50, P95 = rank(0.50), rank(0.95)
R.update(dict(PCTLIST="  ".join(f"{t:.1f}" for t in times[:10]) + "\n" + "  ".join(f"{t:.1f}" for t in times[10:]),
              PMEAN=f"{sum(times) / len(times):.1f}", P50=f"{P50:.1f}", P95=f"{P95:.1f}", PMAX=f"{max(times):.1f}"))
o = [DEF]
ox, W = 40, 600; xs = lambda v: ox + v / 10 * W
o.append(f'<line x1="{ox}" y1="110" x2="{ox + W}" y2="110" stroke="{INK}"/>')
for v in range(0, 11):
    o.append(f'<line x1="{f(xs(v))}" y1="110" x2="{f(xs(v))}" y2="115" stroke="{INK}"/>'); o.append(T(xs(v), 128, f"{v} s", 9, MUT, "middle"))
seen = {}
for t in times:
    b = round(t / 0.2) * 0.2
    k = seen.get(b, 0); seen[b] = k + 1
    col = RED if t >= P95 else (BLUE if t <= P50 else TEAL)
    o.append(f'<circle cx="{f(xs(b))}" cy="{102 - k * 11}" r="5" fill="{col}" fill-opacity="0.85"/>')
mean = sum(times) / len(times)
for v, lab, col, y, anc in ((P50, f"p50 = {P50:.1f} s", BLUE, 24, "end"), (mean, f"average = {mean:.1f} s", MUT, 24, "start"), (P95, f"p95 = {P95:.1f} s", RED, 24, "start")):
    o.append(f'<line x1="{f(xs(v))}" y1="{y + 4}" x2="{f(xs(v))}" y2="108" stroke="{col}" stroke-width="1.4" stroke-dasharray="4 3"/>')
    o.append(T(xs(v) + (4 if anc == "start" else -4), y, lab, 9.6, col, anc, "800"))
o.append(T(ox + W / 2, 150, "response time of 20 requests", 9.5, INK, "middle", "700"))
o.append(T(xs(9.6), 84, "slow outlier", 8.8, RED, "middle", "700"))
R['PCTFIG'] = "\n    ".join(o)

# ---------- SYNCASYNC ----------
o = [DEF]
o.append(T(8, 16, "Synchronous", 10.5, BLUE, "start", "800"))
o.append(rbox(8, 26, 96, 34, BG, MUT, 6, 1.1)); o.append(T(56, 47, "Caller", 9.6, INK, "middle", "700"))
o.append(rbox(300, 26, 96, 34, LBL, BLUE, 6, 1.2)); o.append(T(348, 47, "Model API", 9.6, BLUE, "middle", "700"))
o.append(arrow(105, 37, 298, 37, "mb", BLUE, 1.4)); o.append(T(200, 32, "request", 8.8, BLUE, "middle"))
o.append(arrow(299, 52, 106, 52, "mb", BLUE, 1.4)); o.append(T(200, 66, "response (caller waits ~2–6 s)", 8.8, BLUE, "middle"))
o.append(T(430, 40, "for: chat, anything a person", 9.2, INK)); o.append(T(430, 54, "is waiting for right now", 9.2, INK))
o.append(f'<line x1="8" y1="82" x2="672" y2="82" stroke="{LBL}" stroke-width="2"/>')
o.append(T(8, 100, "Asynchronous", 10.5, TEAL, "start", "800"))
o.append(rbox(8, 112, 96, 34, BG, MUT, 6, 1.1)); o.append(T(56, 133, "Caller", 9.6, INK, "middle", "700"))
o.append(arrow(105, 129, 140, 129, "mt", TEAL, 1.4))
for k in range(5):
    o.append(f'<rect x="{144 + k * 22}" y="117" width="18" height="24" rx="3" fill="{TSOFT}" stroke="{TEAL}"/>')
o.append(T(198, 160, "queue", 9, TEAL, "middle", "700"))
o.append(arrow(255, 129, 290, 129, "mt", TEAL, 1.4))
for k in range(3):
    o.append(rbox(292 + k * 40, 115, 34, 28, TSOFT, TEAL, 5, 1.1)); o.append(T(309 + k * 40, 133, "W", 9, TEAL, "middle", "800"))
o.append(T(352, 160, "workers call the model", 9, TEAL, "middle", "700"))
o.append(T(430, 124, "for: batches, documents, e-mails,", 9.2, INK)); o.append(T(430, 138, "anything that can wait minutes", 9.2, INK))
R['SYNCASYNC'] = "\n    ".join(o)

# ---------- SCALE ----------
o = [DEF]
for k in range(3):
    o.append(rbox(8, 20 + k * 42, 80, 30, BG, MUT, 6, 1.1)); o.append(T(48, 39 + k * 42, f"user {k + 1}", 9.4, INK, "middle", "700"))
    o.append(arrow(89, 35 + k * 42, 148, 77, "ma", MUT, 1.2))
o.append(rbox(150, 56, 100, 42, OSOFT, ORA, 7, 1.3)); lines(o, 200, 74, ["load", "balancer"], 9.6, ORA, weight="800", lh=12)
for k in range(4):
    y = 8 + k * 36
    o.append(rbox(310, y, 130, 28, TSOFT, TEAL, 6, 1.2)); o.append(T(375, y + 18, f"service copy {k + 1}", 9.4, TEAL, "middle", "700"))
    o.append(arrow(251, 77, 308, y + 14, "mt", TEAL, 1.1))
    o.append(arrow(441, y + 14, 498, 77, "mb", BLUE, 1.0))
o.append(rbox(500, 56, 100, 42, LBL, BLUE, 7, 1.3)); lines(o, 550, 74, ["database", "(shared state)"], 9.2, BLUE, weight="800", lh=12)
o.append(T(375, 156, "stateless: any copy can serve any request; add copies to handle more traffic", 9.2, INK, "middle", "700"))
R['SCALE'] = "\n    ".join(o)

# ---------- CACHEASIDE ----------
o = [DEF]
o.append(rbox(10, 50, 110, 40, TSOFT, TEAL, 7, 1.3)); o.append(T(65, 74, "Application", 9.8, TEAL, "middle", "800"))
o.append(rbox(290, 8, 120, 40, PSOFT, PUR, 7, 1.3)); o.append(T(350, 32, "Cache", 9.8, PUR, "middle", "800"))
o.append(rbox(290, 92, 160, 40, LBL, BLUE, 7, 1.3)); lines(o, 370, 108, ["Expensive work", "(model call, database)"], 9.2, BLUE, weight="800", lh=12)
o.append(arrow(121, 60, 288, 28, "mp", PUR, 1.4)); o.append(T(200, 34, "1 · look up", 9.2, PUR, "middle", "700"))
o.append(arrow(121, 80, 288, 112, "mb", BLUE, 1.4)); o.append(T(196, 116, "2 · on a miss: compute", 9.2, BLUE, "middle", "700"))
o.append(f'<path d="M451,112 Q520,70 412,30" fill="none" stroke="{ORA}" stroke-width="1.4" stroke-dasharray="4 3" marker-end="url(#mo)"/>')
o.append(T(500, 66, "3 · store with a TTL", 9.2, ORA, "start", "700"))
R['CACHEASIDE'] = "\n    ".join(o)

# ---------- CTXBUDGET ----------
parts = [("system instructions", 800, INK), ("tool descriptions", 1200, ORA), ("conversation history", 3000, PUR),
         ("retrieved documents", 6000, TEAL), ("question", 200, BLUE), ("reserved for answer", 1000, RED)]
WIN = 32000; used = sum(p for _, p, _ in parts)
R['CTXUSED'] = f"{used:,}"; R['CTXWIN'] = f"{WIN:,}"
o = [DEF]
ox, W = 10, 660; sc = W / WIN
o.append(T(ox, 14, f"context window: {WIN:,} tokens (input + output must fit)", 9.6, INK, "start", "800"))
o.append(T(ox + W, 14, f"this request: {used - 1000:,} input + up to 1,000 output", 9.6, INK, "end", "800"))
o.append(f'<rect x="{ox}" y="24" width="{W}" height="32" rx="4" fill="#f1f3f7" stroke="{MUT}" stroke-dasharray="4 3"/>')
x = ox
for i, (n, v, c) in enumerate(parts):
    w = v * sc
    o.append(f'<rect x="{f(x)}" y="24" width="{f(w)}" height="32" fill="{c}" fill-opacity="0.85"/>')
    x += w
o.append(T(x + 10, 45, f"unused: {WIN - used:,} tokens", 9.4, MUT, "start", "700"))
for i, (n, v, c) in enumerate(parts):
    lx = ox + (i % 3) * 225; ly = 82 + (i // 3) * 22
    o.append(f'<rect x="{lx}" y="{ly - 10}" width="12" height="12" rx="2" fill="{c}" fill-opacity="0.85"/>')
    o.append(T(lx + 18, ly, f"{n}: {v:,}", 9.6, INK, "start", "700"))
R['CTXBUDGET'] = "\n    ".join(o)

# ---------- KLARNA ----------
o = [DEF]
o.append(f'<line x1="30" y1="40" x2="650" y2="40" stroke="{INK}" stroke-width="1.6"/>')
for x, d, t, c in ((70, "Feb 2024", "launch: first-month results", TEAL), (560, "May 2025", "course correction", ORA)):
    o.append(f'<circle cx="{x}" cy="40" r="7" fill="{c}"/>'); o.append(T(x, 24, d, 10.5, c, "middle", "800")); o.append(T(x, 60, t, 9.2, INK, "middle", "700"))
cards = [("2.3 million", "conversations, month 1", TEAL), ("2/3", "of all service chats", TEAL), ("≈ 700", "full-time agents' work", TEAL),
         ("11 → <2 min", "time to resolve", TEAL), ("−25%", "repeat inquiries", TEAL), ("35+ / 23", "languages / markets", TEAL)]
for i, (big, small, c) in enumerate(cards):
    x = 10 + (i % 3) * 122; y = 76 + (i // 3) * 64
    o.append(rbox(x, y, 114, 56, TSOFT, c, 7, 1.2)); o.append(T(x + 57, y + 24, big, 13, c, "middle", "800")); o.append(T(x + 57, y + 42, small, 8.6, MUT, "middle"))
o.append(rbox(396, 76, 276, 120, OSOFT, ORA, 8, 1.4))
lines(o, 534, 98, ["CEO to Bloomberg: cost had been too", "dominant a factor, and quality suffered.", "", "Klarna recruits human agents again,", "so customers can always reach a person."], 9.6, INK, weight="700", lh=15)
R['KLARNA'] = "\n    ".join(o)

# ---------- exercise solution numbers ----------
qs = 15000 * 3 * 30
cLe = 1200 * 3 / 1e6 + 250 * 15 / 1e6; cSe = 1200 * 0.25 / 1e6 + 250 * 1.25 / 1e6
R.update(dict(EXQ=f"{qs:,}", EXCL=f"{cLe:.5f}", EXCS=f"{cSe:.7f}", EXCR=f"{0.8 * cSe + 0.2 * cLe:.5f}",
              EXML=f"{qs * cLe:,.0f}", EXMR=f"{qs * (0.8 * cSe + 0.2 * cLe):,.0f}"))

for k, v in R.items():
    s = s.replace("{{" + k + "}}", v)
left = [p for p in s.split("{{")[1:]]
if left:
    raise SystemExit("unfilled placeholders: " + ", ".join(p.split("}}")[0] for p in left))
open(out, "w").write(s)
print("wrote", out)

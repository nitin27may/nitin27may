"""Generate profile README graphics: banner with stats, principles strip, project cards, architecture."""
import sys, pathlib
out = pathlib.Path(sys.argv[1])
FONT = "-apple-system,BlinkMacSystemFont,'Segoe UI','Noto Sans',Helvetica,Arial,sans-serif"
MONO = "ui-monospace,SFMono-Regular,'SF Mono',Menlo,Consolas,monospace"
TEAL, GOLD = "#0d9488", "#D4AF37"

def svg(w, h, body, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'font-family="{FONT}" role="img" aria-label="{title}"><title>{title}</title>{body}</svg>\n')

# ---------- theme palettes for transparent graphics ----------
# ink/mute/line/panel/pstroke: architecture graphic. tile/tstroke/tmute/num/pill/pillink: tiles and cards.
P = {
 "light": dict(ink="#0f172a", mute="#475569", line="#94a3b8", panel="#f1f5f9", pstroke="#cbd5e1",
               tile="#f8fafc", tstroke="#d0d7de", tmute="#475569", num="#0f766e", pill="#e2e8f0", pillink="#334155"),
 "dark":  dict(ink="#f1f5f9", mute="#94a3b8", line="#64748b", panel="#161f2e", pstroke="#334155",
               tile="#131c2b", tstroke="#30394a", tmute="#9aa7b8", num="#2dd4bf", pill="#243044", pillink="#cbd5e1"),
}

# ---------- banner (one version: a dark brand panel reads on both themes; stats sit along its bottom edge) ----------
def banner():
    H = 380
    nodes = [(905, 135), (1010, 60), (1010, 135), (1010, 210), (1115, 97), (1115, 172)]
    edges = [(0, 1), (0, 2), (0, 3), (1, 4), (2, 4), (2, 5), (3, 5)]
    g = ''.join(f'<line x1="{nodes[a][0]}" y1="{nodes[a][1]}" x2="{nodes[b][0]}" y2="{nodes[b][1]}" stroke="#2dd4bf" stroke-opacity=".45" stroke-width="2"/>' for a, b in edges)
    for i, (x, y) in enumerate(nodes):
        g += (f'<circle cx="{x}" cy="{y}" r="17" fill="{GOLD}"/><circle cx="{x}" cy="{y}" r="27" fill="none" stroke="{GOLD}" stroke-opacity=".35" stroke-width="2"/>'
              if i == 0 else f'<circle cx="{x}" cy="{y}" r="11" fill="#0b1220" stroke="#2dd4bf" stroke-width="2.5"/>')
    grid = ''.join(f'<line x1="{x}" y1="0" x2="{x}" y2="{H}" stroke="#94a3b8" stroke-opacity=".05"/>' for x in range(40, 1200, 40))
    grid += ''.join(f'<line x1="0" y1="{y}" x2="1200" y2="{y}" stroke="#94a3b8" stroke-opacity=".05"/>' for y in range(20, H, 40))
    items = [("15+", "years building", "enterprise systems"), ("280+", "GitHub stars across", "open-source projects"),
             ("34", "chapters in the agent", "framework course"), ("90+", "articles on architecture", "and AI agents")]
    st = f'<rect x="0" y="268" width="1200" height="{H-268}" fill="#020617" fill-opacity=".45"/><line x1="0" y1="268" x2="1200" y2="268" stroke="#334155"/>'
    NW, LW = 25, 7.9  # rough glyph widths for the 40px numbers and 16px labels
    widths = [len(n) * NW + 12 + max(len(a), len(c)) * LW for n, a, c in items]
    gap = (1200 - 64 - 48 - sum(widths)) / 3
    x = 64
    for (n, a, c), w in zip(items, widths):
        off = len(n) * NW + 12
        st += (f'<text x="{x:.0f}" y="338" font-size="40" font-weight="800" fill="#2dd4bf">{n}</text>'
               f'<text x="{x+off:.0f}" y="318" font-size="16" fill="#cbd5e1">{a}</text>'
               f'<text x="{x+off:.0f}" y="339" font-size="16" fill="#cbd5e1">{c}</text>')
        x += w + gap
    body = f'''<defs><linearGradient id="bg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#0b1220"/><stop offset="1" stop-color="#0f2a33"/></linearGradient>
<clipPath id="r"><rect width="1200" height="{H}" rx="18"/></clipPath></defs>
<g clip-path="url(#r)"><rect width="1200" height="{H}" fill="url(#bg)"/>{grid}{st}<rect x="0" y="0" width="8" height="{H}" fill="{TEAL}"/></g>
<rect x=".5" y=".5" width="1199" height="{H-1}" rx="18" fill="none" stroke="#334155"/>
<text x="64" y="72" font-size="17" font-weight="700" fill="#5eead4" letter-spacing="3">NITIN SINGH  ·  SOLUTIONS ARCHITECT</text>
<text x="64" y="130" font-size="45" font-weight="800" fill="#f8fafc">Enterprise AI agent systems,</text>
<text x="64" y="184" font-size="45" font-weight="800" fill="#f8fafc">designed <tspan fill="{GOLD}">and shipped.</tspan></text>
<text x="64" y="230" font-size="21" fill="#cbd5e1">Keyless  ·  Zero trust  ·  Observable from the first commit</text>
{g}'''
    return svg(1200, H, body, "Nitin Singh, Solutions Architect. Enterprise AI agent systems, designed and shipped. Keyless, zero trust, observable from the first commit. 15+ years building enterprise systems, 280+ GitHub stars, a 34-chapter agent framework course, 90+ articles.")

# ---------- principles strip: four tiles, the "How I work" section ----------
PRINCIPLES = [
 ("Keyless", ["Managed and workload", "identity. No secrets to", "leak or rotate."]),
 ("Zero trust", ["Every call authenticated.", "User identity carried to", "agents and tools."]),
 ("Observable", ["Traces, logs, and token", "and cost tracking from", "the first deployment."]),
 ("Governed AI", ["Evals, guardrails, and", "human approval on", "actions that matter."]),
]
def principles(t):
    p = P[t]; b = ""; w = 285
    for i, (title, lines) in enumerate(PRINCIPLES):
        x = i * (w + 20)
        b += f'<rect x="{x+1}" y="1" width="{w-2}" height="164" rx="12" fill="{p["tile"]}" stroke="{p["tstroke"]}" stroke-width="1.5"/>'
        b += f'<rect x="{x+22}" y="22" width="34" height="5" rx="2.5" fill="{GOLD if i == 0 else TEAL}"/>'
        b += f'<text x="{x+22}" y="62" font-size="24" font-weight="800" fill="{p["ink"]}">{title}</text>'
        for j, l in enumerate(lines):
            b += f'<text x="{x+22}" y="{92+j*24}" font-size="18.5" fill="{p["tmute"]}">{l}</text>'
    return svg(1200, 166, b, "How I work. Keyless: managed and workload identity, no secrets to leak or rotate. Zero trust: every call authenticated, user identity carried to agents and tools. Observable: traces, logs, and token and cost tracking from the first deployment. Governed AI: evals, guardrails, and human approval on actions that matter.")

# ---------- project cards: one SVG per repo, shown two to a row and linked to the repo ----------
# Tags and star floors are static. Recheck them against each repo's description when editing.
CARDS = {
 "ms-graph-mcp": ("ms-graph-mcp", ["MCP server giving AI agents 85 Microsoft Graph tools.", "Delegated OAuth: the agent acts as the signed-in user."], ["Python", "MCP", "Entra ID"], ""),
 "mcp-generator": ("mcp-generator", ["Turns an OpenAPI or Swagger spec into a governed,", "portable MCP tool surface."], ["TypeScript", "MCP"], ""),
 "clean-architecture": ("clean-architecture-docker-dotnet-angular", ["Full-stack Clean Architecture reference with", "role-based access control and activity logging."], [".NET 11", "Angular 22", "PostgreSQL"], "60+ stars"),
 "mean-docker": ("mean-docker", ["Containerized MEAN stack reference with JWT auth", "and a CI-verified quick start."], ["Angular 22", "Node 26", "MongoDB 9"], "100+ stars"),
}
def card(key, t):
    p = P[t]; title, lines, tags, stars = CARDS[key]
    b = f'<rect x="1" y="1" width="588" height="198" rx="12" fill="{p["tile"]}" stroke="{p["tstroke"]}" stroke-width="1.5"/>'
    b += f'<text x="26" y="50" font-size="{22 if len(title) > 30 else 25}" font-weight="800" fill="{p["num"]}">{title}</text>'
    for j, l in enumerate(lines):
        b += f'<text x="26" y="{86+j*25}" font-size="18.5" fill="{p["ink"]}">{l}</text>'
    x = 26
    for tag in tags:
        w = len(tag) * 9.4 + 22
        b += f'<rect x="{x}" y="142" width="{w}" height="30" rx="7" fill="{p["pill"]}"/><text x="{x+w/2}" y="162" text-anchor="middle" font-size="15.5" font-family="{MONO}" fill="{p["pillink"]}">{tag}</text>'
        x += w + 9
    if stars:
        b += f'<text x="564" y="163" text-anchor="end" font-size="17" font-weight="700" fill="{GOLD}">{stars}</text>'
    return svg(590, 200, b, f'{title}: {" ".join(lines)} {", ".join(tags)}. {stars}'.strip())

def arch(t):
    p = P[t]
    def box(x, y, w, h, fill, stroke, l1, l2=None, fs=20):
        s = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{fill}" stroke="{stroke}" stroke-width="2"/>'
        cy = y + h / 2
        if l2:
            s += f'<text x="{x+w/2}" y="{cy-4}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#fff">{l1}</text>'
            s += f'<text x="{x+w/2}" y="{cy+19}" text-anchor="middle" font-size="15" fill="#fff" fill-opacity=".9">{l2}</text>'
        else:
            s += f'<text x="{x+w/2}" y="{cy+7}" text-anchor="middle" font-size="{fs}" font-weight="700" fill="#fff">{l1}</text>'
        return s
    def arrow(x1, y1, x2, y2, dash=False):
        d = ' stroke-dasharray="6 6"' if dash else ''
        return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{p["line"]}" stroke-width="2.5"{d} marker-end="url(#a)"/>'
    def label(x, y, s, anchor="middle"):
        return f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-size="15" font-weight="600" fill="{p["mute"]}">{s}</text>'
    b = f'<defs><marker id="a" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0 0L10 5L0 10z" fill="{p["line"]}"/></marker></defs>'
    cy = 215
    # identity band
    b += f'<path d="M190 52 V36 H1010 V52" fill="none" stroke="{TEAL}" stroke-width="2" stroke-dasharray="3 5"/>'
    b += f'<rect x="405" y="22" width="390" height="28" rx="14" fill="{TEAL}"/><text x="600" y="41" text-anchor="middle" font-size="15" font-weight="700" fill="#fff">Signed-in user identity on every hop</text>'
    # user
    b += f'<rect x="20" y="{cy-24}" width="100" height="48" rx="24" fill="none" stroke="{p["line"]}" stroke-width="2"/><text x="70" y="{cy+7}" text-anchor="middle" font-size="19" font-weight="700" fill="{p["ink"]}">User</text>'
    b += arrow(120, cy, 166, cy)
    b += box(170, cy-42, 210, 84, "#1d4ed8", "#93c5fd", "Storefront", "Next.js, streaming chat")
    b += arrow(380, cy, 456, cy) + label(418, cy-12, "JWT")
    b += box(460, cy-42, 230, 84, TEAL, "#5eead4", "Orchestrator", "5 orchestration modes")
    b += arrow(690, cy, 786, cy) + label(738, cy-12, "A2A")
    # agents panel
    b += f'<rect x="790" y="62" width="220" height="306" rx="14" fill="{p["panel"]}" stroke="{p["pstroke"]}" stroke-width="2"/>'
    b += f'<text x="900" y="90" text-anchor="middle" font-size="14" font-weight="700" letter-spacing="1.5" fill="{p["mute"]}">SPECIALIST AGENTS</text>'
    for i, n in enumerate(["Product search", "Orders", "Pricing", "Reviews", "Inventory"]):
        b += box(810, 104 + i*51, 180, 41, "#1d4ed8", "#93c5fd", n, fs=17)
    b += arrow(1010, cy, 1066, cy)
    # database
    b += (f'<path d="M1070 {cy-38} v76 a52 15 0 0 0 104 0 v-76" fill="#475569" stroke="#94a3b8" stroke-width="2"/>'
          f'<ellipse cx="1122" cy="{cy-38}" rx="52" ry="15" fill="#475569" stroke="#94a3b8" stroke-width="2"/>'
          f'<text x="1122" y="{cy+6}" text-anchor="middle" font-size="16" font-weight="700" fill="#fff">PostgreSQL</text>'
          f'<text x="1122" y="{cy+26}" text-anchor="middle" font-size="14" fill="#fff" fill-opacity=".9">pgvector</text>')
    # approval + telemetry
    b += arrow(520, cy+42, 520, 316) + label(510, 294, "policy-routed", "end")
    b += box(430, 320, 180, 46, "#15803d", "#4ade80", "Human approval", fs=17)
    b += arrow(672, cy+42, 672, 316, dash=True) + label(682, 294, "traces, cost", "start")
    b += box(622, 320, 160, 46, "#475569", "#94a3b8", "OpenTelemetry", fs=17)
    return svg(1200, 390, b, "Architecture of e-commerce-agents: a user reaches a Next.js storefront, which calls an orchestrator with a JWT. The orchestrator calls five specialist agents over A2A (product search, orders, pricing, reviews, inventory), backed by PostgreSQL with pgvector. Risky actions route to human approval, and traces and cost go to OpenTelemetry. The signed-in user's identity is carried on every hop.")

(out / "banner.svg").write_text(banner())
for t in P:
    (out / f"principles-{t}.svg").write_text(principles(t))
    (out / f"architecture-{t}.svg").write_text(arch(t))
    for k in CARDS:
        (out / f"card-{k}-{t}.svg").write_text(card(k, t))

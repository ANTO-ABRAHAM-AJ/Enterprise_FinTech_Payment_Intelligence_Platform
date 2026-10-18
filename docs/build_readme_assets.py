"""Build the SVG graphics used by the front-page README (docs/assets/).

Each graphic is written in a dark and a light version so GitHub can show the
one that matches the reader's theme:

    banner        title + 775 transactions, one of them fraud (the real rate: 1 in 775)
    kpis          six headline numbers: the data, the gap, the model
    leakage       Random Forest metrics before and after the leakage check

The numbers come from the project's documented results:
    02_SQL_Analytics/03_Fraud_Analytics_Results.md        (volume, fraud rate, value, flagged)
    04_Machine_Learning/notebooks/06_Model_Evaluation_Results.md  (model metrics)

dashboard-fraud.png and dashboard-xai.png are the Phase 05 screenshots cropped to the report
canvas (Power BI ribbon removed); the originals stay in 05_Business_Intelligence/images/.

Usage (no extra packages needed):
    python docs/build_readme_assets.py
"""
from pathlib import Path

OUT = Path(__file__).resolve().parent / "assets"
FONT = "Segoe UI, -apple-system, Helvetica Neue, Arial, sans-serif"

# ---- documented results -----------------------------------------------------
TRANSACTIONS = 6_362_620
FRAUDS = 8_213
FLAGGED_BY_RULE = 16
FRAUD_VALUE_B = 12.06          # billion, simulated currency units
AVG_FRAUD_M = 1.46             # million
METRICS = [  # metric, original model, after leakage check (Random Forest, test set)
    ("Precision", 95.72, 78.47),
    ("Recall", 99.45, 84.97),
    ("F1 score", 97.55, 81.59),
    ("ROC-AUC", 99.88, 99.23),
]
ONE_IN = round(TRANSACTIONS / FRAUDS)   # 775

THEMES = {
    "dark": {"bg": "#0A1022", "panel": "#101830", "line": "#22304F", "ink": "#EEF2FF", "ink2": "#A5B4CF",
             "ink3": "#6B7A99", "blue": "#60A5FA", "fraud": "#FB7185", "gold": "#FBBF24", "green": "#34D399",
             "dot": "#2A3A60", "grey": "#7C8BA8"},
    "light": {"bg": "#F7F9FC", "panel": "#FFFFFF", "line": "#DCE3EE", "ink": "#0B1736", "ink2": "#475569",
              "ink3": "#64748B", "blue": "#2563EB", "fraud": "#E11D48", "gold": "#B45309", "green": "#059669",
              "dot": "#CBD5E1", "grey": "#94A3B8"},
}


def esc(s: str) -> str:
    return s.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")


def text(x, y, s, size, fill, weight=400, anchor="start", extra=""):
    return (f'<text x="{x}" y="{y}" font-size="{size}" fill="{fill}" font-weight="{weight}" '
            f'text-anchor="{anchor}" {extra}>{esc(s)}</text>\n')


def svg_open(w, h, title):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" '
            f'role="img" aria-label="{esc(title)}" font-family="{FONT}">\n<title>{esc(title)}</title>\n')


# ---- banner -----------------------------------------------------------------
def banner(theme):
    t = THEMES[theme]
    W, H = 1280, 440
    g = svg_open(W, H, f"Enterprise FinTech Payment Intelligence Platform. 1 in {ONE_IN} transactions is fraud.")
    gx, gy, cols, rows, step = 770, 44, 31, 25, 14     # 31 x 25 = 775 transactions
    fraud_i = 13 * cols + 20                             # the one fraudulent transaction
    fx, fy = gx + (fraud_i % cols) * step, gy + (fraud_i // cols) * step
    g += f"""<defs>
  <linearGradient id="scan" x1="0" x2="1">
    <stop offset="0" stop-color="{t['blue']}" stop-opacity="0"/>
    <stop offset="0.85" stop-color="{t['blue']}" stop-opacity="0.22"/>
    <stop offset="1" stop-color="{t['blue']}" stop-opacity="0.75"/>
  </linearGradient>
  <clipPath id="grid"><rect x="{gx - 10}" y="{gy - 10}" width="{cols * step + 6}" height="{rows * step + 6}" rx="8"/></clipPath>
</defs>
<style>
  .sweep {{ animation: sweep 5s linear infinite; }}
  @keyframes sweep {{ 0% {{ transform: translateX(-140px); }} 100% {{ transform: translateX({cols * step + 40}px); }} }}
  .ping {{ transform-box: fill-box; transform-origin: center; animation: ping 2.2s ease-out infinite; }}
  .ping.b {{ animation-delay: 1.1s; }}
  @keyframes ping {{ 0% {{ transform: scale(.5); opacity: .95; }} 100% {{ transform: scale(3.2); opacity: 0; }} }}
  @media (prefers-reduced-motion: reduce) {{ .sweep, .ping {{ animation: none; }} }}
</style>
<rect width="{W}" height="{H}" rx="18" fill="{t['bg']}"/>
"""
    for i in range(cols * rows):
        x, y = gx + (i % cols) * step, gy + (i // cols) * step
        if i != fraud_i:
            g += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="2.3" fill="{t["dot"]}"/>\n'
    g += (f'<g clip-path="url(#grid)"><rect class="sweep" x="{gx - 120}" y="{gy - 10}" width="120" '
          f'height="{rows * step + 6}" fill="url(#scan)"/></g>\n')
    for c in ("", " b"):
        g += f'<circle class="ping{c}" cx="{fx:.1f}" cy="{fy:.1f}" r="6" fill="none" stroke="{t["fraud"]}" stroke-width="2"/>\n'
    g += f'<circle cx="{fx:.1f}" cy="{fy:.1f}" r="5" fill="{t["fraud"]}"/>\n'
    # caption under the grid
    cy = gy + rows * step + 14
    g += f'<circle cx="{gx}" cy="{cy - 4}" r="3" fill="{t["dot"]}"/>' + text(gx + 10, cy, "a transaction", 13, t["ink2"])
    g += f'<circle cx="{gx + 120}" cy="{cy - 4}" r="4" fill="{t["fraud"]}"/>' + text(gx + 130, cy, f"fraud: 1 in every {ONE_IN}", 13, t["ink"], 600)
    # text block
    g += text(64, 92, "FINTECH  ·  PAYMENTS  ·  FRAUD INTELLIGENCE", 15, t["blue"], 700, extra='letter-spacing="2.5"')
    g += text(60, 158, "Enterprise FinTech", 56, t["ink"], 800)
    g += text(60, 222, "Payment Intelligence", 56, t["ink"], 800)
    g += text(60, 286, "Platform", 56, t["blue"], 800)
    g += f'<rect x="64" y="318" width="64" height="4" rx="2" fill="{t["fraud"]}"/>\n'
    g += text(64, 362, f"{TRANSACTIONS / 1e6:.2f} million payments. {FRAUDS:,} frauds.", 21, t["ink"], 500)
    g += text(64, 392, "Find them, explain them, and decide what to do.", 21, t["ink2"], 500)
    return g + "</svg>\n"


# ---- KPI band ---------------------------------------------------------------
def kpis(theme):
    t = THEMES[theme]
    W, H = 1280, 214
    groups = [("THE DATA", "blue", [(f"{TRANSACTIONS / 1e6:.2f}M", "payments analysed", "PaySim, 30 simulated days"),
                                    (f"{FRAUDS / TRANSACTIONS * 100:.2f}%", "fraud rate", f"{FRAUDS:,} fraud cases")]),
              ("THE GAP", "fraud", [(f"{FRAUD_VALUE_B:.2f}B", "lost to fraud", f"avg {AVG_FRAUD_M:.2f}M per fraud"),
                                    (f"{FLAGGED_BY_RULE}", "caught by the old rule", f"of {FRAUDS:,}: {FLAGGED_BY_RULE / FRAUDS * 100:.1f}%")]),
              ("THE MODEL", "green", [(f"{METRICS[1][2]:.1f}%", "of frauds caught", "Random Forest recall"),
                                      (f"{METRICS[0][2]:.1f}%", "of alerts are fraud", "precision, leakage-checked")])]
    g = svg_open(W, H, "Headline results")
    g += f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{t["panel"]}" stroke="{t["line"]}"/>\n'
    col_w = (W - 80) / 6
    for gi, (name, col, items) in enumerate(groups):
        x0 = 40 + gi * 2 * col_w
        g += f'<rect x="{x0:.1f}" y="30" width="{2 * col_w - 24:.1f}" height="3" rx="1.5" fill="{t[col]}"/>\n'
        g += text(round(x0), 58, name, 14, t[col], 700, extra='letter-spacing="2.2"')
        for k, (big, l1, l2) in enumerate(items):
            x = x0 + k * col_w
            if k:
                g += f'<line x1="{x - 14:.1f}" y1="82" x2="{x - 14:.1f}" y2="186" stroke="{t["line"]}"/>\n'
            g += text(round(x), 126, big, 44, t["ink"], 700)
            g += text(round(x), 158, l1, 17, t["ink"], 600)
            g += text(round(x), 182, l2, 14, t["ink2"])
    return g + "</svg>\n"


# ---- leakage dumbbell -------------------------------------------------------
def leakage(theme):
    t = THEMES[theme]
    W, H = 1280, 400
    g = svg_open(W, H, "Random Forest metrics before and after the leakage check")
    g += f'<rect x="1" y="1" width="{W - 2}" height="{H - 2}" rx="16" fill="{t["panel"]}" stroke="{t["line"]}"/>\n'
    g += text(40, 50, "Before and after the leakage check", 28, t["ink"], 700)
    g += text(40, 78, "Four features were found to encode a PaySim simulator artifact. The model was retrained "
              "without them, and the lower numbers are the ones reported.", 17, t["ink2"])
    x0, x1, lo, hi = 230, 1150, 75, 100
    sx = lambda v: x0 + (v - lo) / (hi - lo) * (x1 - x0)
    top = 132
    for v in range(75, 101, 5):
        x = sx(v)
        g += f'<line x1="{x:.1f}" y1="{top - 14}" x2="{x:.1f}" y2="{top + 4 * 54 - 22}" stroke="{t["line"]}"/>\n'
        g += text(round(x), top + 4 * 54 - 2, f"{v}%", 13, t["ink3"], 400, "middle")
    for i, (name, before, after) in enumerate(METRICS):
        y = top + i * 54
        g += text(40, y + 6, name, 20, t["ink"], 600)
        g += f'<line x1="{sx(after):.1f}" y1="{y}" x2="{sx(before):.1f}" y2="{y}" stroke="{t["grey"]}" stroke-width="3" stroke-linecap="round"/>\n'
        g += f'<circle cx="{sx(before):.1f}" cy="{y}" r="8" fill="{t["panel"]}" stroke="{t["grey"]}" stroke-width="3"/>\n'
        g += f'<circle cx="{sx(after):.1f}" cy="{y}" r="9" fill="{t["blue"]}"/>\n'
        drop = before - after
        if drop > 2:
            g += text(round(sx(after) - 16), y + 6, f"{after:.1f}%", 18, t["ink"], 700, "end")
            g += text(round((sx(after) + sx(before)) / 2), y - 12, f"−{drop:.1f} pts", 15, t["ink2"], 600, "middle")
        else:
            g += text(round(sx(after) - 16), y + 6, f"{after:.1f}% (barely moves)", 18, t["ink"], 700, "end")
    ly = H - 30
    g += f'<circle cx="{x0}" cy="{ly - 5}" r="7" fill="{t["panel"]}" stroke="{t["grey"]}" stroke-width="3"/>'
    g += text(x0 + 14, ly, "original model, all features", 15, t["ink2"])
    g += f'<circle cx="{x0 + 250}" cy="{ly - 5}" r="8" fill="{t["blue"]}"/>'
    g += text(x0 + 264, ly, "after the leakage check (reported)", 15, t["ink"], 600)
    return g + "</svg>\n"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    for theme in THEMES:
        (OUT / f"banner-{theme}.svg").write_text(banner(theme), encoding="utf-8")
        (OUT / f"kpis-{theme}.svg").write_text(kpis(theme), encoding="utf-8")
        (OUT / f"leakage-{theme}.svg").write_text(leakage(theme), encoding="utf-8")
    print(f"Wrote 6 SVGs to {OUT}")


if __name__ == "__main__":
    main()

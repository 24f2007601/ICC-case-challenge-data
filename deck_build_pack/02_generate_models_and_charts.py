"""
ICC '27 — Flipkart Case Challenge
Generates ALL 3 reconciled quantitative models (with check rows) +
7 slide-ready 300-DPI PNG charts matching the Google Slides palette.

Usage:
    pip install pandas numpy matplotlib seaborn
    python 02_generate_models_and_charts.py

(If local Python is blocked, paste this entire script into Google Colab and run!)
"""

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# ---------------------------------------------------------------------------
# 0. DESIGN SYSTEM (Matches Option 08 — White Minimal Luxury)
# ---------------------------------------------------------------------------
NAVY = "#0B2A6B"       # Luxury Blue (Primary Brand / Headers)
BLUE = "#2563EB"       # Royal Blue (Chart accent / Flipkart ribbon)
YELLOW = "#FFCB00"     # Solar Yellow (Highlight 1)
ORANGE = "#FF6A00"     # Accent Orange (Highlight 2)
GREEN = "#1B8A5A"      # Semantic Positive (Bridge gains / breakeven)
RED = "#C93B3B"        # Semantic Negative (Losses / risks)
SLATE = "#1E293B"      # Body Text
MUTED = "#64748B"      # Captions / Footnotes
LIGHT_GRAY = "#F2F3F5" # Soft Grey (Cards / Surfaces)
GRID = "#E2E8F0"       # Hairline Gridlines

OUT_DIR = "generated_charts"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.edgecolor": GRID,
    "axes.linewidth": 0.8,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
})

# ---------------------------------------------------------------------------
# 1. SLIDE 3 CHART — Consolidation Illusion & Debt vs. Equity Flip
# ---------------------------------------------------------------------------
def make_slide03_chart():
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.5, 4.4), gridspec_kw={"width_ratios": [1.15, 1]})

    # Left: YoY Growth Comparison (%)
    labels = ["Group Revenue\n(Consolidated)", "Group Net Loss\n(Consolidated)", "Core Mktplace Rev\n(Standalone)", "Core Mktplace Loss\n(Standalone)"]
    vals = [18.2, -2.1, -19.0, 268.0]  # 5498 vs 1494 = +268% (more than tripled)
    colors = [BLUE, GREEN, RED, RED]
    bars = ax1.bar(labels, vals, color=colors, width=0.58, zorder=3)
    ax1.axhline(0, color=NAVY, linewidth=1)
    ax1.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax1.set_title("FY26 YoY Change: Group vs. Core (%)", fontsize=11, fontweight="bold", color=NAVY, pad=10)
    ax1.set_ylabel("YoY Change (%)", fontsize=9, color=SLATE)
    ax1.tick_params(axis="x", labelsize=8)
    for b, v in zip(bars, vals):
        y = v + (6 if v >= 0 else -14)
        txt = f"+{v:.1f}%" if v > 0 else f"{v:.1f}%"
        if v == 268.0:
            txt = ">3x (+268%)"
        ax1.text(b.get_x() + b.get_width() / 2, y, txt, ha="center", va="bottom" if v >= 0 else "top",
                 fontsize=8.5, fontweight="bold", color=NAVY)
    ax1.set_ylim(-55, 315)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    # Right: Debt Replaced Equity (₹ Cr)
    cats = ["Borrowings\n(Year-end)", "Cash Used\nin Ops", "Fresh Equity\nRaised", "Finance\nCosts"]
    fy25 = [5900, 4086, 2745, 649]
    fy26 = [13708, 6525, 0, 1209]
    x = np.arange(len(cats))
    w = 0.35
    b1 = ax2.bar(x - w / 2, fy25, width=w, color="#94A3B8", label="FY25", zorder=3)
    b2 = ax2.bar(x + w / 2, fy26, width=w, color=NAVY, label="FY26", zorder=3)
    ax2.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax2.set_title("Debt Replaced Equity (₹ Cr, Consolidated)", fontsize=11, fontweight="bold", color=NAVY, pad=10)
    ax2.set_xticks(x)
    ax2.set_xticklabels(cats, fontsize=8)
    ax2.set_ylabel("₹ Crore", fontsize=9, color=SLATE)
    for bar_group in (b1, b2):
        for bar in bar_group:
            h = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width() / 2, h + 250, f"{h:,.0f}" if h > 0 else "Nil",
                     ha="center", va="bottom", fontsize=7.5, fontweight="bold", color=NAVY)
    ax2.set_ylim(0, 16200)
    ax2.legend(frameon=False, fontsize=8.5, loc="upper right")
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    plt.tight_layout(pad=1.6)
    plt.savefig(os.path.join(OUT_DIR, "slide03_consolidation_illusion.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 2. MODEL 3 & SLIDE 4 — 6-Business Portfolio 2x2 Matrix
# ---------------------------------------------------------------------------
def make_slide04_portfolio():
    data = [
        ("Core Marketplace\n(PROTECT & PIVOT)", 2.0, 5.0, 16295, NAVY),
        ("Ekart\n(SCALE 3PL)", 4.2, 4.5, 13194, BLUE),
        ("Myntra\n(FIX & TIGHTEN)", 2.8, 4.0, 5243, YELLOW),
        ("Flipkart Minutes\n(PRUNE & INTEGRATE)", 1.5, 4.2, 3500, ORANGE),  # est. size proxy
        ("super.money\n(PAYMENTS ONLY)", 1.5, 3.5, 292, RED),
        ("Cleartrip\n(PARTNER / EXIT)", 1.0, 1.2, 198, MUTED),
    ]
    df = pd.DataFrame(data, columns=["Business", "Standalone_Econ", "Flywheel_Fit", "Revenue_Cr", "Color"])
    print("\n=== MODEL 3A: PORTFOLIO SCORECARD ===")
    print(df[["Business", "Standalone_Econ", "Flywheel_Fit", "Revenue_Cr"]].to_string(index=False))

    fig, ax = plt.subplots(figsize=(7.6, 4.8))
    ax.axvspan(0.5, 3.0, ymin=0.5, ymax=1.0, color="#EFF6FF", alpha=0.6)
    ax.axvspan(3.0, 5.2, ymin=0.5, ymax=1.0, color="#ECFDF5", alpha=0.7)
    ax.axvspan(0.5, 3.0, ymin=0.0, ymax=0.5, color="#FEF2F2", alpha=0.6)
    ax.axvline(3.0, color=GRID, linestyle="--", linewidth=1)
    ax.axhline(3.0, color=GRID, linestyle="--", linewidth=1)

    for _, r in df.iterrows():
        size = max(280, r["Revenue_Cr"] * 0.14)
        ax.scatter(r["Standalone_Econ"], r["Flywheel_Fit"], s=size, color=r["Color"],
                   edgecolors=NAVY, linewidth=1.2, alpha=0.88, zorder=4)
        dx, dy = 0.0, 0.34
        if "super.money" in r["Business"]:
            dx, dy = 0.18, -0.36
        if "Minutes" in r["Business"]:
            dx, dy = -0.05, -0.44
        ax.text(r["Standalone_Econ"] + dx, r["Flywheel_Fit"] + dy, r["Business"],
                ha="center", va="center", fontsize=8, fontweight="bold", color=NAVY,
                bbox=dict(boxstyle="round,pad=0.22", facecolor="white", edgecolor="none", alpha=0.85),
                zorder=6)

    ax.text(0.65, 5.45, "FIX / RESTRUCTURE\n(High fit, weak profit)", fontsize=7.5, color=SLATE, fontweight="bold", va="top")
    ax.text(4.05, 5.45, "SCALE & PROTECT\n(High fit, strong econ)", fontsize=7.5, color=BLUE, fontweight="bold", ha="center", va="top")
    ax.text(0.65, 0.62, "PARTNER / EXIT\n(Low fit, cash drain)", fontsize=7.5, color=RED, fontweight="bold", va="bottom")

    ax.set_xlim(0.5, 5.2)
    ax.set_ylim(0.5, 5.7)
    ax.set_xlabel("Standalone Economics Score (1 = Heavy Loss, 5 = Profitable)", fontsize=9.5, color=NAVY, fontweight="bold")
    ax.set_ylabel("Strategic Flywheel Fit (1 = Low, 5 = Core)", fontsize=9.5, color=NAVY, fontweight="bold")
    ax.set_title("Flipkart 6-Business Portfolio Triage (Bubble = FY26 Revenue)", fontsize=11, fontweight="bold", color=NAVY, pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide04_portfolio_2x2.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 3. MODEL 1 & SLIDE 5 — FY26 -> Run-Rate FY27/28 EBITDA Bridge
# ---------------------------------------------------------------------------
def make_slide05_ebitda_bridge():
    steps = [
        ("FY26 Adj.\nEBITDA", -5891, "start"),
        ("Ads Growth\n(+25% rev)", 1800, "pos"),
        ("Cleartrip\nExit/Partner", 750, "pos"),
        ("super.money\nMktg Cut", 250, "pos"),
        ("Myntra Ad\nDiscipline", 600, "pos"),
        ("Ekart 3PL &\nFreight", 550, "pos"),
        ("Minutes\nPrune*", 1100, "pos"),
        ("Core Ops &\nReturns", 950, "pos"),
        ("Target\nRun-Rate", 109, "total"),
    ]
    df = pd.DataFrame(steps, columns=["Lever", "Impact_Cr", "Type"])
    total_check = df.loc[df["Type"] != "total", "Impact_Cr"].sum()
    assert total_check == 109, f"Bridge mismatch: {total_check}"
    print("\n=== MODEL 1: EBITDA BRIDGE (CHECK PASSED = +₹109 Cr) ===")
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(10.5, 4.3))
    running = 0
    for i, r in df.iterrows():
        if r["Type"] == "start":
            bottom, height, color = r["Impact_Cr"], abs(r["Impact_Cr"]), RED
            running = r["Impact_Cr"]
            label = f"₹{r['Impact_Cr']:,.0f}"
        elif r["Type"] == "total":
            bottom, height, color = 0, r["Impact_Cr"], NAVY
            label = f"+₹{r['Impact_Cr']:,.0f}"
        else:
            bottom = running
            height = r["Impact_Cr"]
            running += height
            color = GREEN
            label = f"+{height:,.0f}"
        ax.bar(i, height, bottom=bottom, width=0.62, color=color, edgecolor="white", linewidth=0.8, zorder=3)
        y_text = (bottom - 260) if r["Type"] == "start" else (bottom + height + 130)
        ax.text(i, y_text, label, ha="center", va="bottom" if r["Type"] != "start" else "top",
                fontsize=8.2, fontweight="bold", color=NAVY)

    ax.axhline(0, color=NAVY, linewidth=1.1, zorder=4)
    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df["Lever"], fontsize=8)
    ax.set_ylabel("₹ Crore", fontsize=9.5, color=SLATE)
    ax.set_ylim(-6800, 950)
    ax.set_title("FY26 → Target Run-Rate Adjusted EBITDA Bridge (₹ Cr, Consolidated)", fontsize=11.5, fontweight="bold", color=NAVY, pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide05_ebitda_bridge.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 4. SLIDE 6 — Seller Revenue Mix Shift (FY25 vs FY26, Fig. 6)
# ---------------------------------------------------------------------------
def make_slide06_revenue_mix():
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    years = ["FY25\n(₹28,890 cr)", "FY26\n(₹39,375 cr)"]
    mkt = np.array([11967, 6719])
    log = np.array([9580, 23059])
    ads = np.array([7343, 9597])

    ax.bar(years, mkt, width=0.52, color=ORANGE, label="Marketplace & Collection (41%→17%)", zorder=3)
    ax.bar(years, log, width=0.52, bottom=mkt, color=NAVY, label="Logistics & Warehousing (33%→59%)", zorder=3)
    ax.bar(years, ads, width=0.52, bottom=mkt + log, color=YELLOW, label="Advertising Services (25%→24%)", zorder=3)

    for i in range(2):
        ax.text(i, mkt[i] / 2, f"₹{mkt[i]:,.0f}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        ax.text(i, mkt[i] + log[i] / 2, f"₹{log[i]:,.0f}", ha="center", va="center", color="white", fontsize=8.5, fontweight="bold")
        ax.text(i, mkt[i] + log[i] + ads[i] / 2, f"₹{ads[i]:,.0f}", ha="center", va="center", color=NAVY, fontsize=8.5, fontweight="bold")

    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax.set_ylim(0, 46000)
    ax.set_ylabel("₹ Crore", fontsize=9, color=SLATE)
    ax.set_title("Flipkart Seller Revenue Mix Flip (+36% Total)", fontsize=10.5, fontweight="bold", color=NAVY, pad=12)
    ax.legend(frameon=False, fontsize=7.5, loc="upper left", bbox_to_anchor=(0, -0.16), ncol=1)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide06_revenue_mix.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 5. MODEL 2 & SLIDE 7 — Per-Order Unit Economics (₹1,500 & ₹600)
# ---------------------------------------------------------------------------
def make_slide07_unit_economics():
    ue = pd.DataFrame([
        ("₹1,500 Home/Kitchen", "Old", 150+20+30+60, 70+22+35+45+3),
        ("₹1,500 Home/Kitchen", "Proposed", 75+25+30+60+45+15, 65+22+25+30+0),
        ("₹600 Fashion/Value", "Old (0% comm)", 0+12+15+55, 58+18+40+20+3),
        ("₹600 Fashion/Value", "Proposed (3-Tribe)", 0+14+12+52+22+6, 46+11+24+5+0),
    ], columns=["Archetype", "Model", "Platform_Take_Rs", "Direct_Cost_Rs"])
    ue["Contribution_Rs"] = ue["Platform_Take_Rs"] - ue["Direct_Cost_Rs"]
    print("\n=== MODEL 2: PER-ORDER UNIT ECONOMICS ===")
    print(ue.to_string(index=False))

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 4.1))
    for ax, arch in zip((ax1, ax2), ["₹1,500 Home/Kitchen", "₹600 Fashion/Value"]):
        sub = ue[ue["Archetype"] == arch]
        x = np.arange(len(sub))
        w = 0.26
        ax.bar(x - w, sub["Platform_Take_Rs"], width=w, color=NAVY, label="Platform Take (₹)", zorder=3)
        ax.bar(x, sub["Direct_Cost_Rs"], width=w, color="#94A3B8", label="Direct Cost (₹)", zorder=3)
        c_colors = [BLUE if v >= 0 else ORANGE for v in sub["Contribution_Rs"]]
        ax.bar(x + w, sub["Contribution_Rs"], width=w, color=c_colors, label="Contribution (₹)", zorder=3)

        for idx, (_, row) in enumerate(sub.iterrows()):
            ax.text(idx - w, row["Platform_Take_Rs"] + 8, f"₹{row['Platform_Take_Rs']}", ha="center", fontsize=8, fontweight="bold", color=NAVY)
            ax.text(idx, row["Direct_Cost_Rs"] + 8, f"₹{row['Direct_Cost_Rs']}", ha="center", fontsize=8, fontweight="bold", color=SLATE)
            y_c = row["Contribution_Rs"] + (8 if row["Contribution_Rs"] >= 0 else -16)
            sign = "+" if row["Contribution_Rs"] >= 0 else ""
            ax.text(idx + w, y_c, f"{sign}₹{row['Contribution_Rs']}", ha="center", fontsize=8.5, fontweight="bold",
                    color=BLUE if row["Contribution_Rs"] >= 0 else ORANGE)

        ax.axhline(0, color=NAVY, linewidth=1)
        ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
        ax.set_xticks(x)
        ax.set_xticklabels(sub["Model"], fontsize=9, fontweight="bold")
        ax.set_title(arch, fontsize=11, fontweight="bold", color=NAVY, pad=10)
        ax.set_ylabel("₹ per Order", fontsize=9, color=SLATE)
        ax.spines["top"].set_visible(False)
        ax.spines["right"].set_visible(False)
    ax1.set_ylim(0, 345)
    ax2.set_ylim(-95, 190)
    ax1.legend(frameon=False, fontsize=8, loc="upper right")

    plt.tight_layout(pad=1.5)
    plt.savefig(os.path.join(OUT_DIR, "slide07_unit_economics.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 6. SLIDE 8 — AppsFlyer Retention Crisis (Fig. 4)
# ---------------------------------------------------------------------------
def make_slide08_retention():
    fig, ax = plt.subplots(figsize=(5.5, 3.3))
    metrics = ["Day-30\nRetention", "Spend to Bring\nUsers Back", "Spend to Win\nNew Users"]
    vals = [-41, -42, 10]
    colors = [ORANGE, RED, YELLOW]
    bars = ax.barh(metrics, vals, color=colors, height=0.52, zorder=3)
    ax.axvline(0, color=NAVY, linewidth=1)
    ax.grid(axis="x", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for b, v in zip(bars, vals):
        x = v + (2.5 if v >= 0 else -2.5)
        ha = "left" if v >= 0 else "right"
        ax.text(x, b.get_y() + b.get_height() / 2, f"{v:+d}%", va="center", ha=ha,
                fontsize=9.5, fontweight="bold", color=NAVY)
    ax.set_xlim(-62, 28)
    ax.set_title("India Shopping Apps: Q4 '25 → Q2 '26 Change", fontsize=10, fontweight="bold", color=NAVY, pad=10)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide08_retention_appsflyer.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 7. APPENDIX — Flipkart Minutes Dark-Store Daily Profit Heatmap
# ---------------------------------------------------------------------------
def make_appendix_heatmap():
    orders = [600, 800, 1100, 1300]
    aovs = [350, 450, 550, 650]
    margin_pct = 0.22   # gross margin before delivery
    delivery_cost = 62  # ₹/order
    fixed_tier2 = 12000 # illustrative daily fixed cost (₹) — ~40% below metro

    grid = []
    for o in orders:
        row = [(o * (a * margin_pct - delivery_cost) - fixed_tier2) / 1000 for a in aovs]
        grid.append(row)
    hm_df = pd.DataFrame(grid, index=[f"{o}/day" for o in orders], columns=[f"₹{a}" for a in aovs])
    print("\n=== APPENDIX: TIER-2 DARK STORE DAILY PROFIT (₹ '000) ===")
    print(hm_df.round(1).to_string())

    fig, ax = plt.subplots(figsize=(6.4, 3.8))
    sns.heatmap(hm_df, annot=True, fmt=".1f", cmap="RdYlGn", center=0,
                cbar_kws={"label": "Daily Profit (₹ '000)"}, ax=ax, linewidths=0.8)
    ax.set_title("Minutes Tier-2 Dark Store Profit Sensitivity (₹ '000/day)", fontsize=10.5, fontweight="bold", color=NAVY, pad=10)
    ax.set_xlabel("Average Order Value (AOV)", fontsize=9, color=NAVY)
    ax.set_ylabel("Orders per Day", fontsize=9, color=NAVY)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "appendix_minutes_heatmap.png"), dpi=300, bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    make_slide03_chart()
    make_slide04_portfolio()
    make_slide05_ebitda_bridge()
    make_slide06_revenue_mix()
    make_slide07_unit_economics()
    make_slide08_retention()
    make_appendix_heatmap()
    print(f"\nDone! Saved 7 slide-ready PNG charts to ./{OUT_DIR}/")

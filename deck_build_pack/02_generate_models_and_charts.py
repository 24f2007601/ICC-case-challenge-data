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
# 0. DESIGN SYSTEM (Option 08 Editorial Luxury + Warm Cream Canvas)
# ---------------------------------------------------------------------------
NAVY = "#0B2A6B"       # Luxury Blue (Primary Brand / Headers)
BLUE = "#2563EB"       # Royal Blue (Chart accent / Flipkart ribbon)
YELLOW = "#F5B800"     # Warm Solar Yellow (Highlight 1, legible on white)
ORANGE = "#D95300"     # Editorial Orange (Highlight 2, high contrast)
GREEN = "#166534"      # Deep Positive Green (Bridge gains / breakeven)
RED = "#B91C1C"        # Deep Negative Red (Losses / risks)
SLATE = "#2C3545"      # Warm Charcoal Body Text
MUTED = "#6B655B"      # Warm Muted Captions / Footnotes
LIGHT_GRAY = "#F8F4EC" # Warm Ivory Cream Pill / Callout Fill
GRID = "#E5DDD0"       # Soft Sand Hairline Gridlines

OUT_DIR = "generated_charts"
os.makedirs(OUT_DIR, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Serif",
    "axes.edgecolor": "#D6CEC0",
    "axes.linewidth": 0.9,
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "axes.titleweight": "bold",
    "xtick.color": SLATE,
    "ytick.color": SLATE,
    "text.color": SLATE,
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
# 2. MODEL 3 & SLIDE 4 — 6-Business Portfolio 2x2 Matrix (Zero-Overlap!)
# ---------------------------------------------------------------------------
def make_slide04_portfolio():
    # (label, x=Standalone Econ, y=Flywheel Fit, rev_cr, color, dx, dy, ha, is_proxy)
    data = [
        ("Core Marketplace\n₹16,295 cr · PROTECT & RESET", 2.0, 5.0, 16295, NAVY,   0.0,  0.58, "center", False),
        ("Ekart\n₹13,194 cr (69% int.)\nSCALE 3PL",        4.2, 4.5, 13194, BLUE,   0.0, -0.78, "center", False),
        ("Myntra\n₹5,243 cr · FIX & TIGHTEN",              2.8, 4.0,  5243, YELLOW, 0.25,  0.56, "center", False),
        ("Flipkart Minutes*\n(Rev undisclosed)\nPRUNE & INTEGRATE", 1.5, 4.2, 3500, ORANGE, -0.78, 0.05, "center", True),
        ("super.money\n₹292 cr · PAYMENTS ONLY",           1.5, 3.5,   292, RED,    0.05, -0.45, "left",   False),
        ("Cleartrip\n₹198 cr · PARTNER / EXIT",            1.0, 1.2,   198, MUTED,  0.34,  0.00, "left",   False),
    ]
    df = pd.DataFrame(data, columns=[
        "Business", "Standalone_Econ", "Flywheel_Fit", "Revenue_Cr", "Color", "dx", "dy", "ha", "is_proxy"
    ])
    print("\n=== MODEL 3A: PORTFOLIO SCORECARD ===")
    print(df[["Business", "Standalone_Econ", "Flywheel_Fit", "Revenue_Cr"]].to_string(index=False))

    fig, ax = plt.subplots(figsize=(8.6, 5.1))
    ax.axvspan(0.4, 3.0, ymin=0.49, ymax=1.0, color="#EFF6FF", alpha=0.55)
    ax.axvspan(3.0, 5.2, ymin=0.49, ymax=1.0, color="#ECFDF5", alpha=0.65)
    ax.axvspan(0.4, 3.0, ymin=0.0, ymax=0.49, color="#FEF2F2", alpha=0.55)
    ax.axvline(3.0, color=GRID, linestyle="--", linewidth=1.1)
    ax.axhline(3.0, color=GRID, linestyle="--", linewidth=1.1)

    for _, r in df.iterrows():
        size = max(280, r["Revenue_Cr"] * 0.13)
        ls = "--" if r["is_proxy"] else "-"
        lw = 1.8 if r["is_proxy"] else 1.2
        alpha = 0.78 if r["is_proxy"] else 0.92
        ax.scatter(r["Standalone_Econ"], r["Flywheel_Fit"], s=size, color=r["Color"],
                   edgecolors=NAVY, linewidth=lw, linestyle=ls, alpha=alpha, zorder=4)
        tx = r["Standalone_Econ"] + r["dx"]
        ty = r["Flywheel_Fit"] + r["dy"]
        ax.annotate(
            r["Business"],
            xy=(r["Standalone_Econ"], r["Flywheel_Fit"]),
            xytext=(tx, ty),
            ha=r["ha"], va="center",
            fontsize=7.6, fontweight="bold", color=NAVY,
            bbox=dict(boxstyle="round,pad=0.25", facecolor="white", edgecolor="#E2E8F0", linewidth=0.7, alpha=0.95),
            arrowprops=dict(arrowstyle="-", color="#94A3B8", lw=0.8, shrinkA=2, shrinkB=10),
            zorder=6,
        )

    ax.text(0.50, 5.58, "FIX / RESTRUCTURE\n(High fit, weak profit)", fontsize=7.4, color=SLATE, fontweight="bold", va="top")
    ax.text(4.10, 5.58, "SCALE & PROTECT\n(High fit, strong econ)", fontsize=7.4, color=BLUE, fontweight="bold", ha="center", va="top")
    ax.text(0.50, 0.52, "PARTNER / EXIT\n(Low fit, cash drain)", fontsize=7.4, color=RED, fontweight="bold", va="bottom")

    ax.set_xlim(0.25, 5.2)
    ax.set_ylim(0.35, 5.8)
    ax.set_xlabel("Standalone Economics Score (1 = Heavy Loss, 5 = Profitable)", fontsize=9.5, color=NAVY, fontweight="bold")
    ax.set_ylabel("Fit with Core Marketplace (1 = Low, 5 = High)", fontsize=9.5, color=NAVY, fontweight="bold")
    ax.set_title("Flipkart 6-Business Portfolio Triage (Bubble = FY26 Standalone Revenue)", fontsize=11, fontweight="bold", color=NAVY, pad=12)
    fig.text(0.5, 0.01, "*Flipkart Minutes revenue is undisclosed; dashed bubble represents an illustrative size proxy.",
             ha="center", fontsize=7.3, color=MUTED, style="italic")
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout(rect=[0, 0.03, 1, 1])
    plt.savefig(os.path.join(OUT_DIR, "slide04_portfolio_2x2.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 3. MODEL 1 & SLIDE 5 — Synced Directly to Model1_EBITDA_Bridge.xlsx (Base, FY28)
# ---------------------------------------------------------------------------
def make_slide05_ebitda_bridge():
    steps = [
        ("FY26\nEBITDA", -5891, "start"),
        ("Ads\nGrowth", 4031, "pos"),
        ("0% Comm.\nAnn.", -538, "neg"),
        ("Delivery\nGST", -300, "neg"),
        ("Logistics\nCost", 686, "pos"),
        ("Overhead\n& Tech", 496, "pos"),
        ("Seller\nMix", 380, "pos"),
        ("Cleartrip\n(Cut+Exit)", 479, "pos"),
        ("super.\nMktg", 116, "pos"),
        ("Myntra\nTurn.", 370, "pos"),
        ("Ekart\n3PL", 56, "pos"),
        ("Minutes\nPrune*", 765, "pos"),
        ("FY28 Base\nEBITDA", 649, "total"),
    ]
    df = pd.DataFrame(steps, columns=["Lever", "Impact_Cr", "Type"])
    total_check = df.loc[df["Type"] != "total", "Impact_Cr"].sum()
    assert abs(total_check - 649) <= 1, f"Bridge mismatch: {total_check} (expected 649±1)"
    print(f"\n=== MODEL 1: EBITDA BRIDGE — SYNCED TO Model1_EBITDA_Bridge.xlsx (Exact = +₹649 Cr, rounded sum = +₹{total_check} Cr) ===")
    print(df.to_string(index=False))

    fig, ax = plt.subplots(figsize=(11.4, 4.9))
    running = 0
    for i, r in df.iterrows():
        val = r["Impact_Cr"]
        if r["Type"] == "start":
            bottom, height, color = val, abs(val), RED
            running = val
            label = f"−₹{abs(val):,.0f}"
            y_text, va = bottom - 180, "top"
        elif r["Type"] == "total":
            bottom, height, color = 0, val, NAVY
            label = f"+₹{val:,.0f}"
            y_text, va = val + 140, "bottom"
        elif val >= 0:
            bottom, height, color = running, val, GREEN
            running += val
            label = f"+{val:,.0f}"
            y_text, va = bottom + height + 110, "bottom"
        else:
            height = abs(val)
            bottom = running + val
            running += val
            color = ORANGE
            label = f"−{height:,.0f}"
            y_text, va = bottom - 110, "top"

        ax.bar(i, height, bottom=bottom, width=0.66, color=color, edgecolor="white", linewidth=0.8, zorder=3)
        ax.text(i, y_text, label, ha="center", va=va, fontsize=7.6, fontweight="bold",
                color=NAVY if r["Type"] != "neg" else "#C2410C")

        # Subtle dashed connector to next step
        if i < len(df) - 1 and r["Type"] != "total":
            ax.plot([i + 0.33, i + 0.67], [running, running], color="#94A3B8", linestyle="--", linewidth=0.75, zorder=2)

    ax.axhline(0, color=NAVY, linewidth=1.1, zorder=4)
    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    ax.set_xticks(range(len(df)))
    ax.set_xticklabels(df["Lever"], fontsize=7.4)
    ax.set_ylabel("₹ Crore", fontsize=9.5, color=SLATE)
    ax.set_ylim(-6850, 1450)
    ax.set_title("FY26 → FY28 Base Scenario Adjusted EBITDA Bridge (₹ Cr, Consolidated)", fontsize=11.5, fontweight="bold", color=NAVY, pad=12)

    # Scenario comparison pill from Model1_EBITDA_Bridge.xlsx
    ax.text(
        0.99, 0.05,
        "Model 1 Scenarios — FY28: Conservative −₹4,115 Cr  |  Base +₹649 Cr  |  Aggressive +₹6,039 Cr\nQ4 FY27 Base Exit Run-Rate: −₹3,089 Cr  (*Minutes = ₹255 cr pruning + ₹510 cr slower openings)",
        transform=ax.transAxes, ha="right", va="bottom", fontsize=7.1, color=NAVY,
        bbox=dict(boxstyle="round,pad=0.35", facecolor=LIGHT_GRAY, edgecolor=GRID, linewidth=0.8),
    )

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

# ---------------------------------------------------------------------------
# 8. SLIDE 5 — Model 1 EBITDA Scenario Comparison (₹ Cr, Consolidated)
# ---------------------------------------------------------------------------
def make_slide05_scenarios():
    labels = ["FY26\nActual", "Q4 FY27\nBase Exit", "FY28\nCons.", "FY28\nBase", "FY28\nAggr."]
    vals = [-5891, -3089, -4115, 649, 6039]
    colors = [RED, "#64748B", ORANGE, GREEN, NAVY]

    fig, ax = plt.subplots(figsize=(5.5, 2.45))
    bars = ax.bar(labels, vals, color=colors, width=0.56, zorder=3)
    ax.axhline(0, color=NAVY, linewidth=1.0, zorder=4)
    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for b, v in zip(bars, vals):
        y = v + (280 if v >= 0 else -300)
        va = "bottom" if v >= 0 else "top"
        txt = f"+₹{v:,.0f}" if v >= 0 else f"−₹{abs(v):,.0f}"
        ax.text(b.get_x() + b.get_width() / 2, y, txt, ha="center", va=va,
                fontsize=7.7, fontweight="bold", color=NAVY)
    ax.set_ylim(-7400, 7600)
    ax.set_ylabel("₹ Crore", fontsize=8.5, color=SLATE)
    ax.tick_params(axis="x", labelsize=7.7)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.set_title("Model 1 Scenarios: Adj. EBITDA (₹ Cr, Cons.)", fontsize=9.8, fontweight="bold", color=NAVY, pad=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide05_scenarios.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 9. SLIDE 6 — FY26 Peer Scale & Losses (Verified Scraped Filings)
# ---------------------------------------------------------------------------
def make_slide06_competitors():
    peers = ["Amazon India*\n(Combined)", "Flipkart Internet\n(Standalone)", "Meesho\n(0% Comm., Cons.)"]
    revs = [39144, 16295, 12626]
    losses = [-2793, -5498, -1358]

    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(6.2, 2.75))
    b1 = ax1.bar(peers, revs, color=[BLUE, NAVY, YELLOW], width=0.55, zorder=3)
    ax1.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for b, v in zip(b1, revs):
        ax1.text(b.get_x() + b.get_width() / 2, v + 1000, f"₹{v:,.0f}", ha="center", va="bottom",
                 fontsize=7.2, fontweight="bold", color=NAVY)
    ax1.set_ylim(0, 47500)
    ax1.set_title("FY26 Revenue (₹ Cr)", fontsize=9.5, fontweight="bold", color=NAVY, pad=8)
    ax1.tick_params(axis="x", labelsize=6.8)
    ax1.tick_params(axis="y", labelsize=7.2)
    ax1.spines["top"].set_visible(False)
    ax1.spines["right"].set_visible(False)

    b2 = ax2.bar(peers, losses, color=[ORANGE, RED, "#64748B"], width=0.55, zorder=3)
    ax2.axhline(0, color=NAVY, linewidth=1.0)
    ax2.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for b, v in zip(b2, losses):
        ax2.text(b.get_x() + b.get_width() / 2, v - 220, f"−₹{abs(v):,.0f}", ha="center", va="top",
                 fontsize=7.2, fontweight="bold", color=NAVY)
    ax2.set_ylim(-6900, 500)
    ax2.set_title("FY26 Net Loss (₹ Cr)", fontsize=9.5, fontweight="bold", color=NAVY, pad=8)
    ax2.tick_params(axis="x", labelsize=6.8)
    ax2.tick_params(axis="y", labelsize=7.2)
    ax2.spines["top"].set_visible(False)
    ax2.spines["right"].set_visible(False)

    fig.text(0.5, -0.02, "*Amazon India sums Seller, Retail, Pay & Wholesale (Seller Services alone: ₹34,967 cr rev, −₹390 cr loss).",
             ha="center", fontsize=6.4, color=MUTED, style="italic")
    plt.tight_layout(pad=1.0)
    plt.savefig(os.path.join(OUT_DIR, "slide06_competitors.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 10. SLIDE 8 — Flipkart Black Membership ARR Potential (₹1,499/yr)
# ---------------------------------------------------------------------------
def make_slide08_black_upside():
    stages = ["Current\n(0.35% · 7.6L)", "Midpoint\n(1.0% · 22L)", "Target\n(2.0% · 44L)"]
    arr_cr = [114, 330, 660]  # 7.6L, 22L, 44L x Rs 1,499 / yr
    colors = ["#94A3B8", BLUE, NAVY]

    fig, ax = plt.subplots(figsize=(5.5, 2.3))
    bars = ax.bar(stages, arr_cr, color=colors, width=0.52, zorder=3)
    ax.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for b, v in zip(bars, arr_cr):
        ax.text(b.get_x() + b.get_width() / 2, v + 22, f"₹{v} cr/yr", ha="center", va="bottom",
                fontsize=8.2, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 810)
    ax.set_ylabel("₹ Cr / year", fontsize=8.5, color=SLATE)
    ax.tick_params(axis="x", labelsize=7.8)
    ax.tick_params(axis="y", labelsize=7.5)
    ax.set_title("Flipkart Black Revenue Potential (on 22 cr MAU)", fontsize=9.6, fontweight="bold", color=NAVY, pad=8)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)

    plt.tight_layout()
    plt.savefig(os.path.join(OUT_DIR, "slide08_black_upside.png"), dpi=300, bbox_inches="tight")
    plt.close()

# ---------------------------------------------------------------------------
# 11. APPENDIX A1 — Subsidiary Standalone FY25 vs FY26 Snapshot
# ---------------------------------------------------------------------------
def make_appendix_entity_chart():
    entities = ["Myntra", "Cleartrip", "super.money", "Ekart*"]
    fy25_rev = [6064, 164, 89, 13779]
    fy26_rev = [5243, 198, 292, 13194]
    fy25_net = [549, -628, -148, -1508]
    fy26_net = [-579, -805, -264, -26]

    x = np.arange(len(entities))
    w = 0.35
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(10.2, 3.0))

    b1 = ax1.bar(x - w/2, fy25_rev, width=w, color="#94A3B8", label="FY25", zorder=3)
    b2 = ax1.bar(x + w/2, fy26_rev, width=w, color=NAVY, label="FY26", zorder=3)
    ax1.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for grp in (b1, b2):
        for b in grp:
            h = b.get_height()
            ax1.text(b.get_x() + b.get_width()/2, h + 300, f"{h:,.0f}", ha="center", va="bottom",
                     fontsize=6.8, fontweight="bold", color=NAVY)
    ax1.set_xticks(x); ax1.set_xticklabels(entities, fontsize=8.2, fontweight="bold")
    ax1.set_ylim(0, 16200)
    ax1.set_title("Standalone Revenue (₹ Cr)", fontsize=10, fontweight="bold", color=NAVY, pad=8)
    ax1.legend(frameon=False, fontsize=8)
    ax1.spines["top"].set_visible(False); ax1.spines["right"].set_visible(False)

    b3 = ax2.bar(x - w/2, fy25_net, width=w, color="#94A3B8", label="FY25", zorder=3)
    b4 = ax2.bar(x + w/2, fy26_net, width=w, color=ORANGE, label="FY26", zorder=3)
    ax2.axhline(0, color=NAVY, linewidth=1.0)
    ax2.grid(axis="y", color=GRID, linestyle="--", linewidth=0.6, zorder=0)
    for grp in (b3, b4):
        for b in grp:
            v = b.get_height()
            y = v + (60 if v >= 0 else -70)
            va = "bottom" if v >= 0 else "top"
            txt = f"+{v:,.0f}" if v >= 0 else f"−{abs(v):,.0f}"
            ax2.text(b.get_x() + b.get_width()/2, y, txt, ha="center", va=va,
                     fontsize=6.8, fontweight="bold", color=NAVY)
    ax2.set_xticks(x); ax2.set_xticklabels(entities, fontsize=8.2, fontweight="bold")
    ax2.set_ylim(-1950, 950)
    ax2.set_title("Standalone Net Profit / Loss (₹ Cr)", fontsize=10, fontweight="bold", color=NAVY, pad=8)
    ax2.legend(frameon=False, fontsize=8, loc="upper right")
    ax2.spines["top"].set_visible(False); ax2.spines["right"].set_visible(False)

    fig.text(0.5, -0.02, "*Ekart figures from ICC '27 Pre-Case Fig. 9 (69% internal revenue). Myntra FY25 profit included a deferred tax credit.",
             ha="center", fontsize=6.8, color=MUTED, style="italic")
    plt.tight_layout(pad=1.2)
    plt.savefig(os.path.join(OUT_DIR, "appendix_entity_fy25_fy26.png"), dpi=300, bbox_inches="tight")
    plt.close()

if __name__ == "__main__":
    make_slide03_chart()
    make_slide04_portfolio()
    make_slide05_ebitda_bridge()
    make_slide06_revenue_mix()
    make_slide07_unit_economics()
    make_slide08_retention()
    make_appendix_heatmap()
    make_slide05_scenarios()
    make_slide06_competitors()
    make_slide08_black_upside()
    make_appendix_entity_chart()
    print(f"\nDone! Saved 11 slide-ready PNG charts to ./{OUT_DIR}/")

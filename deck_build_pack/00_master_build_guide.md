# ICC '27 — Master Build Guide & Design System

**Created:** Dec 28, 2026  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**)  
**Submit to:** `iccsubmissions2027@bclub.org.in` (**both `.pptx` AND `.pdf`**)  
**Deck Cap:** **10 Slides TOTAL** (Slides 1–10) + uncounted **Appendix**

---

## 1. Locked Tool Stack (Simple, Zero-Friction, Fast)

| Job | **One Locked Tool** | Why This Tool |
|---|---|---|
| **Presentation Deck** | **Google Slides** *(note: not Google Sheets — Google Slides is the presentation app!)* | Real-time team collaboration, clean browser editing, zero broken PowerPoint version conflicts, and 1-click export to **both PPTX & PDF** (`File → Download`). |
| **Modeling & All Charts** | **Python** (`pandas`, `numpy`, `matplotlib`, `seaborn`) | One config block recalculates all 3 models with zero copy-paste errors and outputs **300-DPI, boardroom-clean PNG charts** matching our exact color palette. |
| **Optional Backup Table Check** | **Google Sheets** *(only if teammates want live dropdowns)* | Optional — export model CSVs from Python and paste in if anyone wants to play with assumptions live during Q&A prep. |

---

## 2. How to Set Up Google Slides in 10 Minutes (Exact Settings)

1. Open Google Slides → **Blank Presentation** → rename to `ICC27_Flipkart_TeamName_Round1`.
2. **Slide Size:** `File → Page setup → Widescreen 16:9` (10 × 5.625 in).
3. **Theme Builder (`Slide → Edit theme`):**
   - **Background:** Solid White `#FFFFFF` (for Slides 2–9 & Appendix); Deep Navy `#0B1F3A` (for Slide 1 Cover & Slide 10 Closing Ask/Thank You).
   - **Font Family:** **Arial** or **Calibri** *(use a universal font — never custom fonts that shift when exported to PDF/PPTX!)*.
   - **Exact Palette (copy-paste hex codes):**
     - **Deep Navy (Headers / Primary Bars):** `#0B1F3A`
     - **Flipkart Blue (Accent / Proposed / Highlights):** `#2874F0`
     - **Flipkart Yellow (Tiny Highlight Only — Badges / Lines):** `#FFC220`
     - **Positive Green (Gains / Breakeven):** `#1B8A5A`
     - **Negative Red (Losses / Risks):** `#C93B3B`
     - **Slate Gray (Body Text):** `#334155`
     - **Card / Box Fill (Light Gray):** `#F4F6F9`
     - **Border / Divider Line:** `#CBD5E1`
4. **Master Typography & Grid:**
   - **Section Kicker (top-left):** `8pt Bold UPPERCASE`, Flipkart Blue `#2874F0` (e.g., `Q1 · PORTFOLIO & CAPITAL STRATEGY`)
   - **Action Title (top):** `17–19pt Bold`, Deep Navy `#0B1F3A`, max **2 lines**, **complete sentence** (*"So what?"*, never a label!)
   - **Thin Accent Divider:** 1pt horizontal rule (`#FFC220` short bar + `#CBD5E1` rest of width) right below the title.
   - **Body Text / Bullets:** `9–10pt Regular`, `#334155` (**bold the key number/phrase** at the start of each bullet).
   - **KPI Hero Numbers:** `24–30pt Bold`, `#0B1F3A` (or `#1B8A5A` / `#C93B3B`).
   - **Mandatory Footer (bottom):** `7pt`, `#64748B` — Left: `Source: ... | Entity Scope: Consolidated / Standalone` · Right: Slide number (`3 / 10`).
5. **The 5-Second Margin Rule:** Keep **0.4 in margin** on all sides and at least **20% empty white space** on every slide. If a slide feels crowded, cut words — **never** shrink fonts below `8.5pt`.

---

## 3. How to Generate All Charts Using Python

Run [02_generate_models_and_charts.py](file:///d:/Projects/ICC%20case%20challenge%20data/deck_build_pack/02_generate_models_and_charts.py) on any laptop with Python installed (or paste it into **Google Colab** if local Python isn't configured!):

```bash
pip install pandas numpy matplotlib seaborn
python 02_generate_models_and_charts.py
```

- It prints **all 3 reconciled model tables** to your terminal (with `Check = 0` verification!).
- It saves **7 crisp 300-DPI PNG charts** into `deck_build_pack/generated_charts/`:
  1. `slide03_consolidation_illusion.png` → Drop into **Slide 3**
  2. `slide04_portfolio_2x2.png` → Drop into **Slide 4**
  3. `slide05_ebitda_bridge.png` → Drop into **Slide 5**
  4. `slide06_revenue_mix.png` → Drop into **Slide 6**
  5. `slide07_unit_economics.png` → Drop into **Slide 7**
  6. `slide08_retention_appsflyer.png` → Drop into **Slide 8**
  7. `appendix_minutes_heatmap.png` → Drop into **Appendix**
- **Tip:** If you don't want to install Python locally, just open **Google Colab** (`colab.research.google.com`), paste `02_generate_models_and_charts.py` into one cell, hit **Run**, and download the generated PNGs!

---

## 4. Export & Submission Checklist (Jan 4, 2027)

- [ ] Read **only** the Action Titles of Slides 1–10 aloud — must tell a complete story in <60 seconds.
- [ ] Verify every number matches across **Slide 2 (Exec Summary)**, **Slide 5 (EBITDA Bridge)**, and **Slide 7 (Unit Economics)**.
- [ ] Confirm every chart has **units (`₹ Cr` / `%`), time period (`FY25`/`FY26`), entity tag (`Consolidated` vs. `Standalone`), and source footnote**.
- [ ] Export `File → Download → Microsoft PowerPoint (.pptx)` **AND** `File → Download → PDF Document (.pdf)`.
- [ ] Open **both** files on a second laptop to check zero clipped text or shifted boxes.
- [ ] Email both attachments to **`iccsubmissions2027@bclub.org.in`** by **6:00 PM IST, Jan 4, 2027** (6-hour safety buffer!).

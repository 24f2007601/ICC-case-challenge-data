# Ashraful — Cross-Cutting Numbers & Modeling Engine

**Project:** ICC '27 — Flipkart: From Growth to Profit (Business Club, IIT Kharagpur — Round 1)  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**) → `iccsubmissions2027@bclub.org.in` (**PPTX + PDF**)  
**Check-in Due:** **2:00 PM IST, Dec 28, 2026** (model scaffolding ready) → **Full models due Dec 29**  
**Primary Ownership:** All **3 Quantitative Models**, Reconciliation across Q1/Q2/Q3, and **Appendix backup math**  
**Tone Target:** *MBB rigor + transparent, student-defensible Excel/Python math (every assumption explicitly stated & labeled).*

> **Golden Rule of Modeling:**
> Never mix **Group Consolidated** (`₹1,45,880 cr` rev, `₹8,468 cr` net loss, `₹5,891 cr` EBITDA loss) with **Flipkart Internet Standalone** (`₹16,295 cr` rev, `₹5,498 cr` net loss) without an explicit entity label!

---

## 1. Data Sources to Pull From
- **`financial_data.md`:** Primary reference — **`[01]`–`[07]`** (Group FY26), **`[08]`** (Flipkart Internet FY25), **`[12]`** (Amazon India FY26), **`[13]`** (Meesho FY26), **`[23]`–`[25]`** (Myntra, Cleartrip, super.money).
- **`charts/`:** All 12 transcribed chart images organized under 8 subfolders:
  - `charts/entrackr-flipkart-fy26-12679687/`
  - `charts/viestories-flipkart-fy26-12680753/`
  - `charts/inc42-flipkart-fy26-576436/`
  - `charts/entrackr-flipkart-internet-fy25-10453435/`
  - `charts/inc42-amazon-india-fy26-574053/`
  - `charts/inc42-meesho-q4-557103/`
  - `charts/inc42-cleartrip-fy26-576669/`
  - `charts/entrackr-supermoney-fy26-12689749/`
- **`ICC '27 Pre-Case.pdf`:** Figures 6, 7, 8, 9, 10, and 11 (exact baseline anchors).

---

## 2. The 3 Must-Build Models (Due Dec 28–29)

### Model 1 — FY26 → FY27 EBITDA Bridge (`−₹5,891 cr → ≥₹0 cr`) *(for Slide 5 — Shagnik)*
- **Columns:** `Lever | Current Base | Key Assumption | FY27 ₹ Cr Impact | Confidence (H/M/L) | Owner`
- **Core levers to quantify:** Ads growth (`₹9,597 cr` base, +31% trend, high incremental margin), Discount & marketing cuts (Cleartrip/Myntra/super.money), Portfolio exits/ring-fencing, Ekart 3PL margin expansion, Dark-store pruning in Minutes, GST/logistics margin management.
- **Required toggle:** *Conservative / Base / Aggressive* — **plus** clearly separate **Q4 FY27 run-rate breakeven** vs. **FY28 full-year sustainable breakeven**.

### Model 2 — Per-Order Seller Take-Rate & Contribution Margin Waterfall *(for Slide 7 — Prithvi)*
- **Two order archetypes:**
  1. High-ticket / Home & Kitchen (`₹1,500`)
  2. Fashion / Value (`₹600`)
- **Compare:** *Current Fee Stack* vs. *Proposed 3-Tribe Architecture*
- **Must include:** Commission, Fixed fee, Collection fee (`~2%` prepaid / `2–3%` COD), Shipping/Fulfilment, Ads, Credit/VAS, **Nov 1, 2026 `5%` no-ITC GST** cost on unregistered delivery, Reverse logistics/returns estimate.
- **Outputs:** *Flipkart Contribution Margin per Order (`₹`, `%`)* **AND** *Median Seller Net Earnings per Order (`₹`, `%`)*.

### Model 3 — Portfolio Scorecard & Dark-Store Break-Even Sensitivity *(for Slide 4 + Appendix — Shagnik)*
- **Portfolio Matrix:** Weighted 1–5 scoring for all 6 businesses (*Standalone Margin, Flywheel Fit, Capital Intensity, Parent Dependence, Exit Value*).
- **Minutes Dark-Store Sensitivity:** Test `600 / 800 / 1,100 / 1,300` orders/day across **Metro** (`1,300/day` BEP, `34%` monthly adoption) vs. **Tier 2** (`800/day` BEP, `~40%` lower fixed costs, `6%` monthly adoption) and AOV assumptions.

### Appendix Backup Sheets
- **4-Anchor Valuation Bridge:** `₹4.70L cr` target / `₹3.59L cr` Jul '26 ESOP / `₹3.01L cr` May '24 round / `₹2.35–2.82L cr` analyst range (vs. `₹1.46L cr` revenue multiple).
- **Entity Reconciliation Table:** Group Consolidated vs. Flipkart Internet Standalone vs. Myntra / Cleartrip / super.money / Ekart (so judges never catch a mismatch).

---

## 3. Recommended Tools & How to Build It
- **Excel / Google Sheets *(primary modeling engine — easiest for team review & judge audit)*:**
  - Use **separate tabs**: `00_Assumptions` (all inputs in blue font), `01_FY26_Baseline` (Consolidated vs. Standalone reconciliation), `02_EBITDA_Bridge`, `03_Unit_Economics`, `04_Portfolio_&_QC`, `05_Valuation_Appendix`.
  - Key features to use: **Data Validation dropdown** (`Conservative / Base / Aggressive` scenario switch using `INDEX/MATCH` or `CHOOSE`), **Data Table** (*Data → What-If Analysis*) for Minutes `Orders/Day × AOV` sensitivity, **Conditional Formatting** (red/green heatmap), and **Waterfall Chart** for Slide 5 & Slide 7.
- **Python *(optional, for fast automation, stress-testing & publication-grade charts)*:**
  - Libraries: `pandas` (clean FY25/FY26 tables & ratios), `numpy` (sensitivity grids), `matplotlib` / `seaborn` (300-DPI waterfalls & heatmaps), `openpyxl` (auto-export sheets/formulas directly to `.xlsx`).
  - *How:* Keep all assumptions in a single Python config dict/CSV so changing one number (e.g., GST `5%` or ad growth `%`) regenerates every table and chart automatically with zero copy-paste errors.
- **Consistency Check:** Run a simple check row (`=SUM(...) − Reported Total = 0`) at the bottom of every reconciliation table so no rounding/mixing error ever slips into a slide.

---

## 4. Update Log / Draft Notes *(Update after Dec 28 Check-in)*
- **Model file path / link:** *TBD*
- **Key reconciled totals (FY26 baseline):** *TBD*
- **Assumptions requiring team sign-off:** *TBD*
- **Open data gaps / flags:** *TBD*

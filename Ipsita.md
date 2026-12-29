# Ipsita — Cross-Cutting Narrative & Deck Engine

**Project:** ICC '27 — Flipkart: From Growth to Profit (Business Club, IIT Kharagpur — Round 1)  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**) → `iccsubmissions2027@bclub.org.in` (**PPTX + PDF**)  
**Check-in Due:** **2:00 PM IST, Dec 28, 2026** (slide skeleton & master template ready)  
**Primary Ownership:** Master PPT Template, Intro/Thank You, Visual Storytelling across **Slides 1–10**, Exec Summary polish, Rehearsal Q&A Lead  
**Tone Target:** *MBB rigor + IIT 3rd-year student-friendly plain English (no buzzwords, airtight math, 5-second scannable slides).*

---

## 1. Key Constraints (Strict 10-Slide Total Deck Cap)
- **Team target: 10 slides TOTAL** (including Intro, Executive Summary, main content, and Thank You) — **only Appendix sits outside the 10 slides.**
- **Note:** PDF p. 26 technically permits 10 *content* slides + uncounted front/back, so keeping the whole main deck to **10 crisp slides** makes it tighter, punchier, and easy for Round 1 judges to finish fast.
- **Mandatory Executive Summary slide** — Slide 2, where judges form their first impression.
- **Submission format:** Both **PPTX and PDF** mailed to `iccsubmissions2027@bclub.org.in`.
- **Evaluation Criteria:** *(1) Quality of Analysis, (2) Creativity, (3) Feasibility of the Solution, (4) Overall Presentation.*

---

## 2. Master Template Specs — Option 08: White Minimal Luxury *(Set Up in Google Slides)*
- **Source Reference:** [iic design system new.jpeg](file:///d:/Projects/ICC%20case%20challenge%20data/iic%20design%20system%20new.jpeg) (full details in [00_master_build_guide.md](file:///d:/Projects/ICC%20case%20challenge%20data/deck_build_pack/00_master_build_guide.md)).
- **Color Palette:** Pure White canvas `#FFFFFF` (even Cover & Closer!), Luxury Blue `#0B2A6B`, Royal Blue `#2563EB`, Solar Yellow `#FFCB00`, Accent Orange `#FF6A00`, Soft Grey `#F2F3F5`, Charcoal text `#1E293B`, Muted `#64748B`, Semantic Green `#1B8A5A` / Red `#C93B3B`.
- **Typography (Add via Google Slides `More fonts`):**
  - **Headlines / Action Titles / Cover:** **`Playfair Display`** Bold (`42–48pt` cover · `18–21pt` action titles, max 2 lines)
  - **Body / Tables / Labels / Captions:** **`Inter`** (`9–10pt` body · `8–9pt` tables/charts · `6.5–7.5pt` footer)
- **Visual Motifs:** Subtle angled blue/yellow/orange ribbons on Cover (Slide 1) & Closer (Slide 10); clean **12-column grid** (`0.35 in` margin, 20–30% white space); **numbered circular pills (`01` Blue · `02` Yellow · `03` Orange · `04` Luxury Blue)**; thin-stroke outline icons inside `#F2F3F5` circles.
- **Mandatory Footer on Every Slide:** Hairline `#E2E8F0` rule → Left: `Source + Entity Scope (Consolidated / Standalone)` · Right: bold slide number (`03`).

---

## 3. Exact 10-Slide Total Deck Blueprint
| Slide | Owner | Core Purpose / Visual |
|---|---|---|
| **Slide 1** | **Ipsita** | Title / Intro slide (Team, ICC '27, Date) |
| **Slide 2** | **Prithvi** + Ipsita | **Mandatory Executive Summary** — 1-page thesis + 3-pillar summary + FY26→FY27 KPI strip |
| **Slide 3** | **Shagnik** + Ipsita | Context & "Consolidation Illusion" (Group `+18%` vs. Core `−19%`) + Debt/Equity flip |
| **Slide 4** | **Shagnik** + Ashraful | Q1 — 6-Business Portfolio Triage (**2×2 Matrix**) + compact **Minutes Dark-Store Box** |
| **Slide 5** | **Shagnik** + Ashraful | Q1 — EBITDA Bridge (`−₹5,891 cr → ≥₹0 cr`) & Debt/Asset Plan |
| **Slide 6** | **Prithvi** + Ashraful | Q2 — Revenue-Mix Pivot (Fig. 6) + **3-Tribe Fee Architecture**, Credit & GST Fix |
| **Slide 7** | **Prithvi** + Ashraful | Q2 — Per-Order Economics Waterfall (`₹1,500` & `₹600`) & Balanced KPIs |
| **Slide 8** | **Srijit** + Ipsita | Q3 — Retention Crisis (Fig. 4) + Ecosystem Loyalty Spine (`Black`) + 2-Phase AI & 3 Segments |
| **Slide 9** | **Prithvi** + Ipsita | Governance, Risks & Rohit Bhagat's 100-Day Transition Plan |
| **Slide 10** | **Ipsita** + Prithvi | **Closing Board Ask & Thank You** (3 concrete Day-1 approvals) |
| *Appendix* | **Ashraful** + All | Uncounted backup: P&L tables, Valuation math, Dark-store sensitivity, Journey friction audit, Source Index |

---

## 4. Recommended Tools & How to Build It
- **Google Slides *(primary locked deck tool — native `Playfair Display` + `Inter` + easy PPTX/PDF export!)*:**
  - Go to **Font dropdown → `More fonts`** and add **`Playfair Display`** and **`Inter`**.
  - Use **Theme Builder** (`Slide → Edit theme`) to lock Pure White `#FFFFFF`, Option 08 colors, hairline footer rule, slide numbers, and subtle bottom micro-bar (`#2563EB` · `#FFCB00` · `#FF6A00`) once.
  - Export cleanly on Jan 4: `File → Download → .pptx` **AND** `.pdf` — test on a second laptop before mailing `iccsubmissions2027@bclub.org.in`.
- **Python (`02_generate_models_and_charts.py`) *(all data charts!)*:** Already updated to the exact Option 08 hex palette — run locally or in **Google Colab**, then drop the 300-DPI PNGs straight into Slides 3–8 & Appendix.
- **Canva / Figma *(optional, thin-stroke outline icons only)*:** Export clean transparent SVG/PNG icons (bag, chart, globe, shield, heart, truck) for `#F2F3F5` circular badges.

---

## 5. Rehearsal & Final Quality Gate (Jan 1–4)
- **Jan 1–2:** Play the **hostile Board Member / Walmart CFO** during rehearsals. Hammer weak claims, convert missing proof into Appendix slides.
- **Title-Only Read Test:** Read *only* the Action Titles of Slides 1–10 aloud — they must tell a complete, logical story in under 60 seconds.
- **Jan 4:** Verify zero broken fonts/charts on a second laptop, export **PPTX + PDF**, and submit by **6:00 PM IST**.

---

## 5. Update Log / Draft Notes *(Update after Dec 28 Check-in)*
- **Template file / link:** *TBD*
- **Slide layout status (1–10):** *TBD*
- **Visual / story fixes from rehearsals:** *TBD*
- **Open questions / blockers:** *TBD*

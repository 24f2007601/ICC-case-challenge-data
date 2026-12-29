# ICC '27 — Master Build Guide & Design System (Option 08: White Minimal Luxury)

**Updated:** Dec 29, 2026 — synced to [iic design system new.jpeg](file:///d:/Projects/ICC%20case%20challenge%20data/iic%20design%20system%20new.jpeg)  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**)  
**Submit to:** `iccsubmissions2027@bclub.org.in` (**both `.pptx` AND `.pdf`**)  
**Deck Cap:** **10 Slides TOTAL** (Slides 1–10) + uncounted **Appendix**

---

## 1. Locked Tool Stack

| Job | **One Locked Tool** | Why This Tool |
|---|---|---|
| **Presentation Deck** | **Google Slides** | Native access to **`Playfair Display`** & **`Inter`**, real-time team editing, and 1-click export to **both PPTX & PDF** (`File → Download`). |
| **Modeling & All Charts** | **Python** (`pandas`, `numpy`, `matplotlib`, `seaborn`) | One config block recalculates all 3 models with zero copy-paste errors and outputs **300-DPI PNG charts** matched exactly to Option 08 colors. |
| **Optional Backup Check** | **Google Sheets** | Optional — export model CSVs from Python if anyone wants live sliders during Q&A prep. |

---

## 2. Option 08 — White Minimal Luxury Design System

### A. Exact Color Palette (from Design System Board)
| Role | Name | Hex Code | Where to Use |
|---|---|---|---|
| **Primary Canvas** | **Pure White** | **`#FFFFFF`** | Background for **all slides** (including Cover & Thank You!) |
| **Primary Brand / Dark** | **Luxury Blue** | **`#0B2A6B`** | Headlines, primary chart bars, key dark nodes (`04`), strong callouts |
| **Highlight 1** | **Solar Yellow** | **`#FFCB00`** | Accent bars, node `02`, small edge ribbons, ads/highlight series |
| **Highlight 2** | **Accent Orange** | **`#FF6A00`** | Strategic accent, node `03`, growth/target bars, key callout squares |
| **Surface / Cards** | **Soft Grey** | **`#F2F3F5`** | Card backgrounds, subtle table headers, callout boxes, KPI strips |
| *Chart Accent Blue* | *Royal Blue* | *`#2563EB`* | Secondary chart blue (node `01`, Flipkart brand ribbon / series) |
| *Body Text* | *Charcoal Slate* | *`#1E293B`* | Readable body copy, bullets, table text |
| *Muted / Captions* | *Cool Slate* | *`#64748B`* | Section kickers, source footnotes, subtle axis labels |
| *Semantic Positive* | *Emerald* | *`#1B8A5A`* | Only for EBITDA Bridge positive gains / breakeven |
| *Semantic Negative* | *Crimson* | *`#C93B3B`* | Only for losses, negative cash burn, risk flags |

### B. Exact Typography (Both Free in Google Slides!)
Go to **Font dropdown → `More fonts`** in Google Slides and add both **`Playfair Display`** and **`Inter`**.

| Element | Font | Weight | 16:9 Google Slides Size | Color |
|---|---|---|---:|---|
| **Cover Title (Slide 1)** | `Playfair Display` | Bold / SemiBold | **42–48 pt** | `#0B2A6B` |
| **Slide Action Title** | `Playfair Display` | Bold | **18–21 pt** *(max 2 lines)* | `#0B2A6B` |
| **Hero KPI Number** | `Playfair Display` *(or `Inter`)* | Bold | **26–32 pt** | `#0B2A6B` / `#1B8A5A` / `#FF6A00` |
| **Section Kicker (top-left)** | `Inter` | Bold `UPPERCASE` | **7.5–8 pt** | `#64748B` (+ tiny `#FF6A00` square) |
| **Subhead / Card Title** | `Inter` | SemiBold / Bold | **10.5–11.5 pt** | `#0B2A6B` |
| **Body / Bullets** | `Inter` | Regular *(bold lead)* | **9–10 pt** | `#1E293B` |
| **Table / Chart Labels** | `Inter` | Regular / Medium | **8–9 pt** | `#334155` |
| **Footer / Source / Caption** | `Inter` | Regular | **6.5–7.5 pt** | `#64748B` |

*(Poster-to-slide note: the design board shows 4K scale `H1 72 / H2 40 / Body 14 / Caption 10`; the sizes above keep the exact same visual hierarchy on a 10 × 5.625 in 16:9 slide.)*

### C. Signature Editorial Motifs (Use Lightly & Consistently!)
- **12-Column Grid:** `0.35 in` outer margin (~24px feel), crisp alignment, **20–30% empty white space**.
- **Color Micro-Squares & Edge Ribbons:** On Slide 1 (Cover) and Slide 10 (Closing Ask / Thank You), use subtle **Royal Blue / Solar Yellow / Accent Orange** angled corner shapes or thin bottom edge strip (`0.08 in` thick). Keep **content slides (2–9)** clean white!
- **Numbered Step Pills (`01` → `02` → `03` → `04`):** Use circular color-coded nodes — `01` Royal Blue `#2563EB`, `02` Solar Yellow `#FFCB00`, `03` Accent Orange `#FF6A00`, `04` Luxury Blue `#0B2A6B` — for flows (Slide 8 Loyalty Journey, Slide 9 100-Day Plan).
- **Outline Iconography:** Thin single-stroke icons inside circular `#F2F3F5` / `#E2E8F0` borders (shopping bag, bar chart, globe, shield, heart, delivery truck).
- **Minimal Hairline Footer:** Thin `#E2E8F0` rule at the bottom → Left: `Source: ... | Scope: Consolidated / Standalone` · Right: **`03`** (slide number in `#0B2A6B` bold).

---

## 3. Google Slides Theme Setup (10 Minutes)
1. **Slide Size:** `File → Page setup → Widescreen 16:9` (10 × 5.625 in).
2. **Add Fonts:** Font menu → `More fonts` → check **`Playfair Display`** and **`Inter`**.
3. **Edit Theme (`Slide → Edit theme`):**
   - Set slide background to **`#FFFFFF` (Pure White)** across master layouts.
   - Lock the **Section Kicker**, **Playfair Display Action Title**, **hairline footer rule**, and tiny **3-color micro-bar** (`#2563EB` · `#FFCB00` · `#FF6A00`) at the bottom edge of Cover & Closer.
4. **Drop In Python Charts:** Run `02_generate_models_and_charts.py` (locally or in **Google Colab**) and insert the 7 generated 300-DPI PNGs into **Slides 3–8 & Appendix**.

---

## 4. Export & Submission Checklist (Jan 4, 2027)
- [ ] **Font Check:** Confirm `Playfair Display` and `Inter` render cleanly after exporting **both `.pptx` AND `.pdf`** on a second laptop. *(Google Slides embeds fonts cleanly in PDF; if a PPTX viewer lacks Playfair Display, Google's PDF copy preserves the exact look!)*
- [ ] **Title-Only Read Test:** Read *only* the Playfair Action Titles of Slides 1–10 aloud (<60 seconds, complete story).
- [ ] **Numbers & Scope Check:** Verify *Consolidated* vs. *Standalone* tags on every chart and match Slide 2 (Exec Sum) with Slides 5 & 7.
- [ ] Email both attachments to **`iccsubmissions2027@bclub.org.in`** by **6:00 PM IST, Jan 4, 2027**.

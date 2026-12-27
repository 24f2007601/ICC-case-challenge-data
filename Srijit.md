# Srijit — Q3 Lead (Customer Experience, Retention & Technology)

**Project:** ICC '27 — Flipkart: From Growth to Profit (Business Club, IIT Kharagpur — Round 1)  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**) → `iccsubmissions2027@bclub.org.in` (**PPTX + PDF**)  
**Check-in Due:** **2:00 PM IST, Dec 28, 2026**  
**Primary Slides Owned:** **Slide 8 (Q3 — Retention, Ecosystem Loyalty Spine, Sequenced AI & Segments)** + **1 Appendix Backup Slide** *(Detailed Journey Pain-Point Audit)*  
**Tone Target:** *MBB rigor + IIT 3rd-year student-friendly plain English (no buzzwords, airtight math, 5-second scannable slides).*

> **Ground-Truth Rule (Cash Constraint!):**
> Flipkart has **no fresh equity**, **`₹6,525 cr`** operating cash burn (+60% YoY), and must reach EBITDA breakeven. Every tech/retention recommendation must be **low-cost first, AI bets later**.

---

## 1. What to Read First
- **`ICC '27 Pre-Case.pdf`:**
  - **Pages 7–8:** Customers, Loyalty (Plus vs. Black `₹1,499/yr`, `~7.6L` members), AI/Search (voice, Flippi, SLAP, Shopsy AI), Post-checkout returns friction (2–10 day window, max 1 replacement, rigid electronics refunds, Open Box limits, NCH complaints), and **Figure 4** (retention chart).
  - **Pages 9–10:** Gen Z & Tier 2+ growth, BBD stats, 4-front competition.
  - **Pages 16–18:** Flipkart Minutes (especially **standalone app test** vs. integrating into main app).
  - **Page 25:** Exact wording of **Question 3**.
- **`article_data_source.md`:**
  - **`[01]`** Bain *How India Shops Online 2026* — *Exec Summary*, *Q-commerce*, and *Conversational Commerce* (Gen Z `40–45%`, Tier 2+ `~50%` incremental orders, AI agents, sub-5-min Q-commerce sessions).
  - **`[04]`** Shopsy AI-native / gamified relaunch (May 2026).
  - **`[21]`** Flipkart WAU growth vs. Amazon & Meesho.
  - **`[22]`** Myntra/Flipkart festive fashion share drop (`89% → 76.8%`).
  - **`[24]` & `[25]`** Flipkart Minutes in smaller cities & vs. quick-commerce leaders.
  - **`[28]`** AppsFlyer report landing page (source for Figure 4).
- **`financial_data.md` (cash-constraint proof):**
  - **`[23]`** Myntra ad spend `₹2,326.5 cr` (+10.5%, ~41% of expenses while revenue fell 13.5%).
  - **`[24]`** Cleartrip marketing & ad spend `₹133.8 cr` (+30.9%, losing `₹805 cr`).
  - **`[25]`** super.money marketing spend `₹341 cr` (> `₹292 cr` revenue).

---

## 2. Step-by-Step Story to Build
1. **Diagnose the "Leaky Bucket" (Psychology + Data):**
   - Connect **Figure 4** (`+10%` spend on new users, `−42%` retention spend, `−41%` Day-30 retention, paid installs > organic) with **post-checkout pain points** (returns/refunds/Open Box/NCH complaints).
   - *Core insight:* Flipkart pays more to buy users, spends less to keep them, and loses trust right after checkout.
2. **Build the Ecosystem Spine & Tech Roadmap (Single Crisp Slide 8):**
   - *Left Panel:* **Figure 4** retention bar chart + **One ID, One Cart, One Loyalty Graph** across Flipkart + Myntra + Minutes + Cleartrip + super.money. Fix **Flipkart Black** (`₹1,499/yr`, `~7.6L / 22 cr MAU = ~0.35%` penetration) with tiered/Prime-style bundling. Take a clear stance: **integrate Minutes inside the main Flipkart app** (don't split traffic).
   - *Right Panel:* **2-Phase Tech / AI Roadmap** (cost-sequenced!):
     - **Phase 1 (0–6 mo, low cost):** Returns/refund UX clarity, automated pickup tracking, Open Box transparency, unified login + cross-sell nudges.
     - **Phase 2 (6–18 mo, higher-ROI bets):** Hindi/regional voice search (Tier 2+), Flippi/SLAP strictly for *discovery → conversion*, Shopsy gamification for Gen Z.
   - *Bottom Strip — 3 Segment Plays:*
     - **Gen Z (`40–45%` shoppers):** Gamified discovery, Shopsy, creator/trend drops, Myntra link.
     - **Tier 2+ (`~65%` new shoppers):** Vernacular voice search, COD/trust cues, Shopsy value funnel.
     - **Premium / Electronics (`63–64%` share):** Flipkart Black perks, hassle-free warranty/exchange, Open Box clarity.
3. **KPIs & Trade-offs (compact footer box on Slide 8):** Day-30 retention, organic vs. paid install share, Black membership penetration, orders/customer/year, cross-platform attach rate. Trade-offs: *low-cost retention fixes vs. AI spend under zero equity* and *ecosystem bundling vs. CCI/antitrust optics & data privacy*.
4. **Appendix Backup Slide (uncounted):** Full *Discover → Buy → Deliver → Return → Repeat* journey pain-point audit & NCH complaint cluster table.

---

## 3. Recommended Tools & How to Build It
- **PowerPoint / Canva / Figma *(best for Slide 8 ecosystem diagram)*:**
  - Draw the **One ID → One Cart → One Loyalty Graph (`Flipkart Black`)** diagram with clean native icons/arrows (keep max 5 nodes: Flipkart, Myntra, Minutes, Cleartrip, super.money).
  - Build the **2-Phase Tech Roadmap** as a crisp 2-row horizontal table (`Phase 1: 0–6 mo` vs. `Phase 2: 6–18 mo`).
- **Excel / Google Sheets *(for retention chart & Black penetration math)*:**
  - Recreate **Figure 4** (`+10%`, `−42%`, `−41%`) as a clean **Bar Chart** with red/green conditional color coding (don't just screenshot the PDF!).
  - Build a tiny 3-row **Black Conversion Calculator**: `22 cr MAU × Target % × ₹1,499/yr` (or tiered price) to justify your target membership revenue.
- **Python *(optional, for sharp cohort/retention visuals)*:**
  - Libraries: `matplotlib` (clean bar chart for Fig. 4 + **cohort retention curve** comparing current vs. post-fix curve), `pandas` (simple table to compare NCH complaint clusters for the Appendix).
- **Mermaid / Excalidraw *(fast draft)*:** Sketch the *Discover → Buy → Deliver → Return → Repeat* journey map for your **Appendix backup slide**, then tidy it into slides.

---

## 4. Check-in Deliverable (Due 2:00 PM, Dec 28)
- Key answer in 2 lines (your Q3 thesis)
- Hard numbers + exact source (`PDF p.X` / `article [XX]` / `financial [XX]`)
- 1 proposed layout/visual for **Slide 8** (+ backup table for Appendix)
- Open question / risk you aren't sure about

## 4. Update Log / Draft Notes *(Update after Dec 28 Check-in)*
- **Key thesis (2 lines):** *TBD*
- **Retention / Black targets & assumptions:** *TBD*
- **Proposed chart/visual specs:** *TBD*
- **Open questions / blockers:** *TBD*

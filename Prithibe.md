# Prithibe — Team Lead & Q2 (Seller Proposition, Fee Architecture & Integration)

**Project:** ICC '27 — Flipkart: From Growth to Profit (Business Club, IIT Kharagpur — Round 1)  
**Deadline:** **11:59 PM, Jan 4, 2027** (internal submit target: **6:00 PM IST, Jan 4**) → `iccsubmissions2027@bclub.org.in` (**PPTX + PDF**)  
**Check-in Due:** **2:00 PM IST, Dec 28, 2026**  
**Primary Slides Owned:** **Slide 2 (Exec Summary)**, **Slides 6–7 (Q2)**, **Slide 9 (100-Day Plan & Risks)**, and closing ask input on **Slide 10**  
**Tone Target:** *MBB rigor + IIT 3rd-year student-friendly plain English (no buzzwords, airtight math, 5-second scannable slides).*

> **Ground-Truth Rule (Never Mix Entities!):**
> - **Flipkart Group (Consolidated, FY26):** Rev `₹1,45,880 cr` (+18%), Net Loss `₹8,468 cr` (−2%), Derived Adj. EBITDA Loss `₹5,891 cr`, Borrowings `₹13,708 cr` (2.3x), Finance Costs `₹1,209 cr` (+86%), Operating Cash Burn `₹6,525 cr` (+60%), Fresh Equity `Nil`.
> - **Flipkart Internet (Standalone, FY26):** Rev `₹16,295 cr` (−19% vs. `₹20,493 cr` FY25), Net Loss `₹5,498 cr`.

---

## 1. What to Read First
- **`ICC '27 Pre-Case.pdf`:**
  - **Pages 5–7:** Seller economics, 4-part fee stack, commission ranges, zero-commission moves (Nov '25 sub-₹1,000, Jul '26 fashion), Flipkart Finance NBFC licence & Dec '26 transfer to PhonePe, Super JIT, Brand Assure, Aug '26 seller penalties, July '26 CCI complaint (33 favoured sellers).
  - **Page 9:** Market shares & Amazon seller base crossing 20 lakh.
  - **Pages 11–12:** **Figure 6** (Seller revenue mix flip: Marketplace `41%→17%`, Logistics `33%→59%`, Ads `25%→24%`), GST recast note.
  - **Page 20:** GST on delivery charges (`₹1,500–2,000 cr` exposure, Nov 1, 2026 `5%` no-ITC rule) & CCPA `₹5L` toy penalty.
  - **Page 24:** Exact wording of **Question 2**.
- **`article_data_source.md`:**
  - **`[02]`** Flipkart zero commission across fashion (Jul 2026)
  - **`[04]`** Shopsy AI-native relaunch (May 2026)
  - **`[06]`** Festive supply chain & Tier 2/3 sellers
  - **`[07]` & `[08]`** Amazon zero referral fees (12.5 cr+ products) & 20 lakh seller milestone
  - **`[16]`** CCPA `₹5L` non-BIS toy fine
  - **`[17]` & `[18]`** West Bengal AAAR GST ruling on delivery charges
  - **`[20]`** Flipkart Finance NBFC licence approval
  - **`[23]`** Flipkart Marketplace 25% seller rise ahead of festive 2025
- **`financial_data.md`:**
  - **`[01]` & `[06]`** Revenue breakup (Marketplace `₹11,967 → ₹6,719 cr`, Logistics `₹9,580 → ₹23,059 cr`, Ads `₹7,343 → ₹9,597 cr`)
  - **`[08]` & `[10]`** Flipkart Internet FY25 baseline & ad income (+27% to `₹6,317 cr`)
  - **`[13]`** Meesho FY26 revenue `₹12,626 cr` with zero commissions
  - **`[14]`** Tax scrutiny over GST billing loophole
- **Local Charts:** `charts/entrackr-flipkart-fy26-12679687/`, `charts/viestories-flipkart-fy26-12680753/`, `charts/inc42-meesho-q4-557103/`

---

## 2. Step-by-Step Story to Build
1. **Slide 6 — Revenue-Mix Pivot + 3-Tribe Fee Architecture + GST Fix:**
   - Top strip: Show why zero commissions on sub-₹1,000 & fashion are permanent (Fig. 6 + Meesho `₹12,626 cr` at 0% commission; Amazon matched). Position **logistics + ads + credit/services** as the real profit engine.
   - Main table — **3-Tribe Fee Architecture:**
     - **Large Brands:** Super JIT + Brand Assure (`11,000+` trademark owners) + premium ads + fulfilment fees.
     - **Small Sellers:** Asset-light partner-bank Growth Capital credit + simplified fee slabs + **reform Aug '26 penalties** (which hurt trust right after commission cuts) + optional compliance/imaging tools.
     - **Value / Tier 2+ Sellers:** Shopsy zero-commission funnel with low-cost logistics.
   - Bottom callouts: **Credit stance** (keep NBFC vs. transfer to PhonePe vs. partner-bank asset-light — defend one) + **GST mitigation** (**Nov 1, 2026 `5%` no-ITC** rule on unregistered delivery).
2. **Slide 7 — Per-Order Unit Economics & Balance Metrics:** Work with **Ashraful** to compare **Old vs. Proposed** waterfall on two orders (`₹1,500` home/electronics and `₹600` fashion/value), proving Flipkart stays contribution-positive *while* median seller take-home improves.
   - **KPIs:** Take-rate/order (`₹` and `%`), ad revenue/seller, seller NPS/retention by tier, repeat-seller order share, contribution margin/order, and the **balance metric**: *median seller earnings growth vs. Flipkart take growth*.
3. **Final Integration (Slide 2 Exec Summary + Slide 9 + Slide 10):** Write **Slide 2 (Exec Summary)** *last* after Slides 3–9 lock. **Slide 9** covers Rohit Bhagat's 30-60-90 day plan, `₹37,600 cr` ESOP dispute, and open regulatory risks. **Slide 10** pairs a crisp 3-point Board approval ask with Thank You. *(Full 10-slide total deck cap; Appendix uncounted.)*

---

## 3. Recommended Tools & How to Build It
- **Excel / Google Sheets *(best for Slide 7 Waterfall & KPIs)*:**
  - Build one **Order Economics** tab with two columns (`₹1,500 Home/Electronics` vs. `₹600 Fashion/Value`) and **Before vs. After** blocks.
  - Use **linked input cells** (blue font) for commission %, fixed fee, collection fee (2% / 2–3%), shipping, ad %, and **5% no-ITC GST**, then auto-compute `Contribution/Order` and `Seller Net Earnings` with simple `SUM` formulas.
  - Highlight the output with Excel's built-in **Waterfall Chart** (*Insert → Chart → Waterfall*).
- **Python *(optional, for fast sanity checks & crisp SVG/PNG charts)*:**
  - Libraries: `pandas` (model table), `matplotlib` (clean high-DPI horizontal/stacked bar & waterfall charts exported at `dpi=300`), `numpy` (quick take-rate sensitivity).
  - *How:* Store fee-stack assumptions in a dict/CSV, compute net margins, export transparent PNGs straight into PowerPoint.
- **PowerPoint / Google Slides *(Slide 6, 9, 10)*:** Use a clean **3-column native table** for the 3-Tribe matrix (easier to tweak than images) and native rounded shapes for the **30-60-90 Day Transition** bar on Slide 9.

---

## 4. Update Log / Draft Notes *(Update after Dec 28 Check-in)*
- **Key thesis (2 lines):** *TBD*
- **Hard numbers & assumptions locked:** *TBD*
- **Proposed chart/visual specs:** *TBD*
- **Open questions / blockers:** *TBD*
- **Cross-team sync notes (Shagnik / Srijit / Ashraful / Ipsita):** *TBD*

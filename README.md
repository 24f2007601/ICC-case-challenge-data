# ICC '27 Deck Build Pack — Chart Generator Setup

This folder contains the build guide, 10-slide blueprint, Nano Banana mockups, and the Python script (`02_generate_models_and_charts.py`) that prints all 3 reconciled models and exports **7 slide-ready 300-DPI PNG charts** to `generated_charts/`.

---

## Quick Start (Using a Virtual Environment)

Open a terminal inside the main project folder (`ICC case challenge data/`) and follow the steps below.

### 1. Create a virtual environment (`venv`)
```powershell
python -m venv .venv
```

### 2. Activate the virtual environment

- **Windows (PowerShell):**
  ```powershell
  .\.venv\Scripts\Activate.ps1
  ```
- **Windows (Command Prompt / CMD):**
  ```cmd
  .venv\Scripts\activate.bat
  ```
- **macOS / Linux:**
  ```bash
  source .venv/bin/activate
  ```

*(PowerShell tip: if script execution is blocked, run `Set-ExecutionPolicy -ExecutionPolicy RemoteSigned -Scope CurrentUser` once.)*

### 3. Install dependencies
```powershell
pip install -r requirements.txt
```

### 4. Run the script
```powershell
python deck_build_pack/02_generate_models_and_charts.py
```

---

## Output

All **7 PNG charts** (styled to **Option 08 — White Minimal Luxury**) are saved to `./generated_charts/`:
- `slide03_consolidation_illusion.png`
- `slide04_portfolio_2x2.png`
- `slide05_ebitda_bridge.png`
- `slide06_revenue_mix.png`
- `slide07_unit_economics.png`
- `slide08_retention_appsflyer.png`
- `appendix_minutes_heatmap.png`

The terminal will also print all 3 model tables (including the EBITDA bridge assertion check = **`+₹109 Cr`**).

---

## Deactivate when done
```powershell
deactivate
```

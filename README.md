# Insurance Agency Performance Dashboard

Interactive **Streamlit** dashboard to explore and rank insurance agencies by performance using the dataset in `finalapi.csv`.

The app provides:
- KPI summary cards (total agencies, product lines, total/average premium)
- **Top** and **Bottom** agency charts (based on premium generation)
- Premium breakdown by **product line**
- Key insights section

---

## Project Structure
- `app.py` — Streamlit application
- `finalapi.csv` — dataset used for ranking and charts
- `requirements.txt` — Python dependencies

---

## Prerequisites
- Python 3.9+ recommended

---

## Install Dependencies
```bash
pip install -r requirements.txt
```

---

## Run the App
```bash
streamlit run app.py
```

Then open the URL shown in your terminal (usually `http://localhost:8501`).

---

## How It Works
### Data
The dashboard loads `finalapi.csv` and performs basic cleaning:
- Removes duplicate rows
- Drops rows missing key fields (`AGENCY_ID`, `PROD_LINE`, `WRTN_PREM_AMT`)

### Filters (Sidebar)
- **Product line**: choose a specific `PROD_LINE` or **All**
- **Top Agencies (N)**: controls how many agencies appear in the Top and Bottom charts (default: 10)

### Ranking Metric
Agencies are ranked by:
- **Total_Performance** = sum of `WRTN_PREM_AMT` across records for each `AGENCY_ID`

Top agencies show the highest totals; bottom agencies show the lowest totals.

---

## Technologies
- [Streamlit](https://streamlit.io/)
- pandas
- seaborn / matplotlib

---

## Notes / Assumptions
- The app expects these columns to exist in `finalapi.csv`:
  - `AGENCY_ID`
  - `PROD_LINE`
  - `WRTN_PREM_AMT`

If your dataset uses different column names, you’ll need to update `app.py` accordingly.


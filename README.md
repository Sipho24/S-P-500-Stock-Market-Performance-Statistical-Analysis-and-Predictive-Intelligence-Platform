# S&P 500 Stock Market Intelligence — Week 6 (Track A: Data Analytics)

**Programme:** AnalystLab Africa — Experience Lab Internship Programme
**Author:** Sipho Madlanga · **Week:** 6 · **Track:** A — Data Analytics · **Date:** 27 November 2026

> A data-driven analysis of four years of S&P 500 daily prices (2014–2017): documented data
> quality, performance and risk analysis across 505 stocks, and an interactive four-page
> Plotly dashboard — with independently validated calculations and evidence-based
> findings and recommendations.

---

## 1. What this project does

This project turns the supplied S&P 500 daily price records into a stock market intelligence
solution:

- a full **data-quality inspection** of the raw file (structure, missing values, duplicates,
  incomplete histories, zero-volume days and impossible price records);
- **performance analysis** across all 505 symbols and a deep comparison of five focus stocks
  (AAPL, MSFT, GOOGL, AMZN, NVDA) on percentage returns, volatility, volume and trends;
- an **interactive four-page Plotly dashboard** (Market Overview, Price Performance, Returns
  & Volatility, Trading Volume) with symbol and date filters;
- **validation** of key calculations by independent re-derivation (4 of 4 checks PASS);
- five evidence-based **findings** and three **recommendations** (see the Executive Summary).

## 2. Data

| Item | Detail |
|---|---|
| Source file | `s_p_500_stock_prices_2014_2017.csv` (supplied by AnalystLab Africa, kept untouched) |
| Records | 497,472 rows × 7 columns (`symbol, date, open, high, low, close, volume`) |
| Coverage | 505 stock symbols · 1,007 trading dates · 2014-01-02 → 2017-12-29 |
| Missing values | 11 open · 8 high · 8 low · 0 close |
| Duplicates | 0 exact rows · 0 duplicate symbol–date pairs |
| Zero-volume rows | 4 (all also missing open/high/low — treated as data gaps) |
| Histories | 479 of 505 symbols have the full 1,007 days; shortest is 18 days |

### Assumptions

- Prices are assumed to be **USD** (the file has no currency column).
- Prices are **NOT adjusted** for stock splits or dividends — long-period returns are
  indicative, and corporate-action artifacts exist in the data (e.g. LNT on 2016-05-19,
  a 2-for-1 split recorded inconsistently, which appears as a −49.45% "return").
- Zero-volume records are excluded from volume averages but kept for price analysis.
- Full anomaly list and cleaning decisions: `Week6_Data_Quality_Assessment.docx`.

## 3. Requirements

Python 3 with:

```bash
pip install pandas numpy matplotlib seaborn plotly ipywidgets
```

## 4. How to run

1. Place the CSV in a `data/` folder next to the notebook — or point `DATA_FILE`
   (the first code cell) at your copy, e.g.:

   ```python
   DATA_FILE = '/Users/yourname/Desktop/Week6_Stock Market/S&P 500 Stock Prices 2014-2017.csv'
   ```

2. Open `week6_stockmarket_final.ipynb` in Jupyter and run
   **Kernel → Restart & Run All**, top to bottom.

3. Everything regenerates into `outputs/` — the prepared dataset, data-quality and
   validation CSVs, the five figure PNGs, and the dashboard HTML export.

Alternatively, run the preparation steps alone as a script:

```bash
python data_preparation.py
```

## 5. Project structure

```text
week6_stockmarket_final.ipynb      # analysis + interactive dashboard (Tasks 1-7)
data_preparation.py                # Tasks 1-2 as a standalone script
outputs/
  ├─ data_quality_assessment.csv   # Task 1 inspection results
  ├─ sp500_prepared.csv            # cleaned dataset + analytical fields
  ├─ comparison_table.csv          # focus-stock evidence table
  ├─ validation_evidence.csv       # 4/4 checks PASS
  ├─ kpi_definitions.csv           # KPI sheet (CSV copy)
  ├─ fig1_closing_price_trends.png … fig5_average_volume.png
  └─ dashboard_price_trend.html    # exported dashboard view
docs/
  ├─ Week6_KPI_Definition_Sheet.docx
  ├─ Week6_Data_Quality_Assessment.docx
  ├─ Week6_Executive_Summary.docx
  ├─ Week6_README.docx
  └─ screenshots/                  # page1 … page4 dashboard screenshots
README.md                          # this file
```

## 6. Key findings (full detail in the Executive Summary)

- **NVDA:** +1,120.05% total return over 2014–2017 — highest of the five focus stocks —
  with the highest volatility of the five (2.37% daily-return std dev).
- **Price level ≠ performance:** GOOGL had the highest closes of the five
  (max $1,085.09) yet the lowest focus-stock return (+89.08%); percentage returns,
  not raw prices, are the fair measure.
- **CHK:** the dataset's worst performer (−85.12%) *and* its most volatile stock (4.55%).
- **Liquidity is concentrated:** BAC averaged ≈89.4M shares/day — over 42× GOOGL's ≈2.1M.
- **Data quality matched the brief exactly**, with 10 additional impossible records
  documented (including the LNT 2016-05-19 split artifact).

## 7. Limitations

- Historical data only (2014–2017). **Not current market performance.**
- **Not investment advice**; past performance does not guarantee future results.
- Prices unadjusted for splits/dividends; volume counts shares, not monetary value.

## 8. Deliverables

| # | Deliverable | File |
|---|---|---|
| 1 | Completed Jupyter Notebook | `week6_stockmarket_final.ipynb` |
| 2 | Python data preparation script | `data_preparation.py` |
| 3 | Interactive dashboard | Notebook Task 5 + `outputs/dashboard_price_trend.html` |
| 4 | Five analytical visualisations | `outputs/fig1…fig5_*.png` |
| 5 | KPI definition sheet | `Week6_KPI_Definition_Sheet.docx` |
| 6 | Data-quality assessment | `Week6_Data_Quality_Assessment.docx` (+ CSV) |
| 7 | Dashboard screenshots | `docs/screenshots/page1…page4.png` |
| 8 | Validation evidence | `outputs/validation_evidence.csv` |
| 9 | Executive summary | `Week6_Executive_Summary.docx` |
| 10 | README documentation | this file (+ `Week6_README.docx`) |

## 9. Tools & attribution

Built with **Python, Jupyter Notebook, pandas, NumPy, Matplotlib, Seaborn, Plotly and
ipywidgets**. Dataset supplied by AnalystLab Africa for the Week 6 assignment.


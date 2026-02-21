# DataCo Supply Chain Analysis

A SQL-based diagnostic analysis identifying **~$1M in annual profit improvement opportunities** for a global e-commerce company.

## Executive Summary

| Metric | Value |
|--------|-------|
| Total Opportunity | ~$1,030,000 |
| Investment Required | ~$57,000 |
| ROI | 18x |
| Payback Period | <1 month |

### Key Findings

1. **Delivery Performance**: First Class shipping has 95% late rate—premium customers receive worst service
2. **Discount Ineffectiveness**: Discounts >10% reduce profit by $3.31/order with no volume increase
3. **Revenue at Risk**: $20.2M exposed to churn from late deliveries

### Recommendations

| Priority | Initiative | Upside |
|----------|------------|--------|
| #1 | Shipping Mode Restructuring | ~$605,000 |
| #2 | Discount Tier Capping (15% soft cap) | ~$175,000 |
| #3 | Customer Retention Campaign | ~$250,000 |

---

## Methodology

### 6-Lever Diagnostic Framework

Systematically assessed business health across:
- Delivery Performance
- Profitability
- Customer Risk
- Discount Effectiveness
- Operational Bottlenecks
- Product Mix

### Tools Used

- **Python**: pandas, sqlite3, matplotlib
- **SQL**: Aggregations, CASE statements, subqueries, window functions
- **Data**: 180,519 orders from Kaggle dataset

---

## Repository Structure
```
├── data/
│   └── DataCoSupplyChainDataset.csv
├── scripts/
│   ├── setup_db.py                 # Creates SQLite database
│   ├── initial_diagnostic.py       # Phase 1: 6-lever assessment
│   ├── further_investigation.py    # Phase 2: Deep-dive analysis
│   ├── quality_check.py            # Data validation
│   └── visualizations/             # All chart generation scripts
├── outputs/
│   └── figures/                    # Generated visualizations
├── report/
│   └── DataCo_Supply_Chain_Analysis.pdf
├── .gitignore
├── README.md
└── requirements.txt
```

---

## How to Run
```bash
# 1. Clone the repository
git clone https://github.com/vanschal/dataco-supply-chain-analysis.git
cd dataco-supply-chain-analysis

# 2. Create virtual environment
python -m venv env
source env/bin/activate  # On Windows: .\env\Scripts\Activate

# 3. Install dependencies
pip install -r requirements.txt

# 4. Set up database
python scripts/setup_db.py

# 5. Run analysis
python scripts/initial_diagnostic.py
python scripts/further_investigation.py

# 6. Generate visualizations
python scripts/visualizations/delivery_performance_visualization.py
# ... (run other visualization scripts)
```

---

## Key Visualizations

### Late Delivery Rate by Shipping Mode
![Late Rate](outputs/figures/chart_late_rate_by_shipping_mode.png)

### Discount Effectiveness
![Discount](outputs/figures/chart_discount_effectiveness.png)

---

## Limitations

- Data from 2015-2017; patterns may have shifted
- Churn estimated (2.5%), not directly measured
- Correlation ≠ causation; A/B testing recommended before implementation

---

## Author

**Jao van Schalkwyk**  
Boston College '27 | Mathematics & Computer Science  
[LinkedIn](https://linkedin.com/in/jao-van-schalkwyk) | [Email](mailto:vanschal@bc.edu)
```

---

## **(5) requirements.txt**
```
pandas
matplotlib
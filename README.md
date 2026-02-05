# Brent Oil Change Point Analysis

**Birhan Energies** — Data-driven insights on how geopolitical and economic events affect Brent oil prices using Bayesian Change Point Analysis.

---

## Project Structure

```
├── data/                 # Main data and processed outputs
│   ├── BrentOilPrices.csv   # Main dataset (daily prices)
│   ├── events.csv        # 15 key oil market events
│   ├── prices_for_api.json
│   └── change_point_results.csv
├── notebooks/            # Analysis notebooks
│   └── change_point_analysis.ipynb
├── docs/                 # Reports and documentation
│   ├── analysis_workflow.md
│   └── assumptions_limitations.md
├── backend/              # Flask API
│   └── app.py
├── frontend/             # React dashboard
└── scripts/              # Helper scripts
    └── prepare_dashboard_data.py
```

---

## Quick Start

### 1. Python Environment

```bash
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # macOS/Linux

pip install -r requirements.txt
```

### 2. Prepare Dashboard Data

If you haven't run the full PyMC notebook yet:

```bash
python scripts/prepare_dashboard_data.py
```

This creates placeholder change point results and processed price JSON.

### 3. Run Full Analysis (Jupyter)

```bash
jupyter notebook notebooks/change_point_analysis.ipynb
```

Run all cells to:
- Perform EDA
- Fit the Bayesian Change Point model (PyMC)
- Export results to `data/`

### 4. Start Backend

```bash
cd backend
pip install -r requirements.txt
python app.py
```

API runs at `http://localhost:5000`

### 5. Start Frontend

```bash
cd frontend
npm install
npm run dev
```

Dashboard runs at `http://localhost:3000`

---

## API Endpoints

| Endpoint | Description |
|----------|-------------|
| `GET /api/prices` | Historical prices (optional: `start_date`, `end_date`, `limit`) |
| `GET /api/events` | Event dataset |
| `GET /api/change-point` | Change point model results |
| `GET /api/summary` | Combined summary |
| `GET /health` | Health check |

---

## Deliverables Checklist

### Task 1 (Interim)
- [x] Analysis workflow document
- [x] Event dataset CSV (15 events)
- [x] Assumptions and limitations
- [x] Communication channels

### Task 2
- [x] Jupyter notebook (EDA + PyMC model)
- [x] Visualizations (posterior, change point on price series)
- [x] Quantified impact statements
- [x] Event association

### Task 3
- [x] Flask backend with documented APIs
- [x] React frontend with Recharts
- [x] Date range filters, event highlight
- [x] Responsive layout

---

## References

- [Bayesian Changepoint Detection with PyMC](https://www.pymc.io/)
- [Change Point Detection in Time Series](https://forecastegy.com/posts/change-point-detection-time-series-python/)
- [MCMC Explained](https://towardsdatascience.com/monte-carlo-markov-chain-mcmc-explained-94e3a6c8de11)

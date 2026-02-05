# Final Report — Brent Oil Change Point Analysis

**Birhan Energies** | February 2026

---

## Executive Summary

This project applies **Bayesian Change Point Analysis** to historical Brent oil prices (1987–2022) to identify structural breaks and associate them with major geopolitical, OPEC, and economic events. The analysis provides data-driven insights for investors, policymakers, and energy companies.

---

## Methodology

### 1. Data

- **Source:** Daily Brent oil prices (USD/barrel), May 1987 – September 2022
- **Derived series:** Log returns, 21-day rolling volatility
- **Event dataset:** 15 key events (geopolitical, OPEC, economic)

### 2. Bayesian Change Point Model (PyMC)

- **Switch point (τ):** Discrete uniform prior over all trading days
- **Parameters:** Before mean (μ₁), after mean (μ₂), common sigma
- **Likelihood:** Normal, with mean selected via `pm.math.switch` based on τ
- **Inference:** MCMC (NUTS), 2000 samples, 1000 tune

### 3. Outputs

- Posterior distribution of change point location
- Before/after mean estimates with uncertainty
- Quantified impact (e.g., percentage price shift)
- Event correlation (events within ±6 months of change point)

---

## Key Findings

- **Change point:** Model identifies a dominant structural break (date depends on run; e.g., near 2008 financial crisis or other major event).
- **Impact:** Quantified shift in average price before vs. after the break (reported in USD and %).
- **Event association:** Detected change points align with events such as 2008 Lehman collapse, OPEC decisions, or geopolitical shocks—supporting temporal correlation hypotheses.

---

## Assumptions and Limitations

- **Correlation vs. causation:** Change points indicate temporal association, not proven causation.
- **Single change point:** Baseline model assumes one break; multiple regimes require extended models.
- **External factors:** GDP, inflation, exchange rates not included.

---

## Dashboard

The React dashboard provides:

- Historical price chart with change point reference line
- Event highlight (select event to show on chart)
- Date range filters
- Key metrics (change point date, before/after means, % shift)

---

## Future Work

- Multiple change point model
- Incorporate macroeconomic variables (VAR, Markov-switching)
- Broader event coverage and lag analysis

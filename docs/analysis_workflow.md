# Birhan Energies — Brent Oil Change Point Analysis

## Interim Report: Task 1 — Analysis Workflow & Foundation

**Prepared for:** Birhan Energies  
**Project:** Change Point Analysis and Statistical Modeling of Brent Oil Prices  
**Date:** February 2026

---

## 1. Data Analysis Workflow

### Step 1: Data Acquisition & Validation
- Load `BrentOilPrices.csv` (daily prices, May 1987 – Sep 2022)
- Parse `Date` column to datetime (format: DD-Mon-YY)
- Validate `Price` column for missing values and outliers
- Create derived series: log returns, rolling volatility

### Step 2: Exploratory Data Analysis (EDA)
- **Trend:** Plot raw price series; identify long-term trends and regime shifts
- **Stationarity:** ADF test on prices and log returns
- **Volatility:** Rolling standard deviation; volatility clustering
- **Distribution:** Histograms of returns; fat tails assessment

### Step 3: Event Dataset Integration
- Merge event dates (10–15 key events) with price series
- Visualize events on price/return charts
- Document event categories: Geopolitical, OPEC, Economic

### Step 4: Bayesian Change Point Model (PyMC)
- Define discrete uniform prior for switch point τ
- Define before/after means (μ₁, μ₂) and switch function
- Specify Normal likelihood; run MCMC sampler
- Check convergence (R-hat, trace plots)

### Step 5: Posterior Analysis
- Plot posterior of τ; identify high-probability change points
- Compare μ₁ vs μ₂; quantify price shifts
- Map change points to event dataset; formulate hypotheses

### Step 6: Insight Generation & Communication
- Write quantified impact statements
- Produce visualizations for stakeholders
- Deliver via dashboard, report, and presentation

---

## 2. Event Dataset Summary

A structured CSV (`data/events.csv`) contains 15 major events:

| Category     | Count | Examples                                      |
|-------------|-------|-----------------------------------------------|
| Geopolitical| 7     | Iraq-Kuwait, 9/11, Iraq War, Arab Spring, Ukraine |
| OPEC        | 4     | 1997 increase, 2014 no-cut, 2016 cut, 2021 gradual |
| Economic    | 4     | 2008 crisis, COVID-19, negative WTI          |

---

## 3. Assumptions and Limitations

### Assumptions
- **Data quality:** No systematic reporting errors in Brent prices
- **Single mean shift:** Model captures one dominant structural break; multiple breaks require extended model
- **Normality:** Likelihood assumes Normal distribution for residuals
- **Temporal alignment:** Event dates approximate onset; lags may exist

### Limitations
- **Correlation vs. causation:** Change points show *temporal association* with events, not proven causation. Many factors (speculation, inventory, non-OECD demand) also influence prices.
- **Single variable:** Model uses only price; no GDP, inflation, or exchange rates
- **Regime simplicity:** Two-regime (before/after) model; real markets may have more regimes
- **Lagged effects:** Events may affect prices with weeks or months delay

### Critical Distinction: Correlation vs. Causation
Identifying a change point near an event date indicates **statistical correlation in time**—prices changed around that time. It does **not** prove the event *caused* the change. Alternative explanations include: coincident shocks, confounding variables, or market anticipation. We report associations and quantified impacts as hypotheses to support decision-making, not as causal claims.

---

## 4. Communication Channels

| Audience           | Channel          | Format                                |
|--------------------|------------------|----------------------------------------|
| Investors          | Dashboard        | Interactive web app (React)            |
| Policymakers       | Report + Briefing| PDF report, executive summary          |
| Energy companies   | API + Dashboard  | REST API, drill-down visualizations    |
| Internal teams     | GitHub           | Code, notebooks, documentation         |

---

## 5. Time Series Properties (Initial EDA)

- **Trend:** Clear upward trend with cyclical swings; non-stationary in levels
- **Stationarity:** Log returns expected to be approximately stationary
- **Volatility:** Clustering observed (high volatility during crises)
- **Modeling choice:** Change point on log returns or normalized prices; Normal likelihood for simplicity

---

## 6. Change Point Model Purpose

Change point models identify **structural breaks**—dates when the statistical properties of the series (e.g., mean, variance) shift. They help:
- Detect when market behavior changed
- Quantify magnitude of shifts
- Associate breaks with events for hypothesis formation
- Support regime-based risk management

**Expected outputs:** Posterior distribution of change point date(s), before/after parameter estimates, uncertainty quantification.

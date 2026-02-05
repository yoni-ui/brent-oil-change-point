# Assumptions and Limitations

## Birhan Energies — Brent Oil Change Point Analysis

---

## Assumptions

1. **Data Quality**
   - Brent oil price data from the source is accurate and free of systematic reporting errors.
   - Date parsing (DD-Mon-YY) is consistent and correctly interpreted.

2. **Model Specification**
   - A single change point (two-regime) model adequately captures the dominant structural break in the period analyzed.
   - Residuals are approximately Normally distributed.
   - The mean shift is the primary structural change; variance shifts are not explicitly modeled in the baseline.

3. **Temporal Alignment**
   - Event dates in the event dataset represent approximate onset dates.
   - Market reactions may occur before (anticipation) or after (lagged response) the stated event date.

4. **Ceteris Paribus**
   - Other factors (e.g., exchange rates, inventories) are held implicit; the model focuses on price level shifts.

---

## Limitations

1. **Correlation vs. Causation**
   - **Critical:** Detecting a change point near an event date indicates a *temporal association*, not proof of causation.
   - Multiple unobserved factors (speculation, policy, weather) may contribute.
   - We report associations and quantified impacts as hypotheses for decision support, not causal conclusions.

2. **Single Variable**
   - The model uses only Brent oil price. GDP, inflation, exchange rates, and other macroeconomic variables are not included.

3. **Regime Simplicity**
   - The baseline model assumes one change point (two regimes). Real markets may have multiple regimes or gradual transitions.

4. **Lagged and Overlapping Effects**
   - Events may affect prices with weeks or months of delay.
   - Multiple events can overlap; attribution to a single event is simplified.

5. **Out-of-Sample**
   - Results apply to the historical sample; future structural breaks are not predicted.

6. **Event Dataset**
   - Events are selected based on literature and expert knowledge; some relevant events may be omitted.

---

## Recommended Use

- Use findings to **inform** investment, policy, and operational decisions.
- Combine with domain expertise and other data sources.
- Treat quantified impacts as **probabilistic statements** with uncertainty, not deterministic truths.

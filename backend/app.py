"""
Birhan Energies - Flask API for Change Point Analysis Dashboard
Serves historical price data, change point results, and event data.
"""

import os
import json
from pathlib import Path
from flask import Flask, jsonify, request
from flask_cors import CORS

app = Flask(__name__)
CORS(app)

BASE = Path(__file__).resolve().parent.parent
DATA_DIR = BASE / "data"
PRICE_CSV = DATA_DIR / "BrentOilPrices.csv"  # Main data source


def load_prices():
    """Load price data from CSV or processed JSON."""
    # Prefer processed JSON if exists
    json_path = DATA_DIR / "prices_for_api.json"
    if json_path.exists():
        with open(json_path) as f:
            return json.load(f)
    # Else load from BrentOilPrices.csv
    import pandas as pd
    csv_path = PRICE_CSV
    df = pd.read_csv(csv_path)
    df.columns = ["Date", "Price"]
    df["Date"] = pd.to_datetime(df["Date"], errors="coerce")
    df = df.dropna()
    df["Price"] = pd.to_numeric(df["Price"], errors="coerce")
    df = df.dropna()
    df["Date"] = df["Date"].dt.strftime("%Y-%m-%d")
    return df[["Date", "Price"]].to_dict(orient="records")


def load_events():
    """Load event dataset."""
    import pandas as pd
    events_path = DATA_DIR / "events.csv"
    df = pd.read_csv(events_path)
    df["date"] = pd.to_datetime(df["date"]).dt.strftime("%Y-%m-%d")
    return df.to_dict(orient="records")


def load_change_point():
    """Load change point results."""
    cp_path = DATA_DIR / "change_point_results.csv"
    if not cp_path.exists():
        return None
    import pandas as pd
    df = pd.read_csv(cp_path)
    return df.iloc[0].to_dict()


@app.route("/api/prices", methods=["GET"])
def api_prices():
    """Historical price data. Optional: start_date, end_date, limit."""
    data = load_prices()
    start = request.args.get("start_date")
    end = request.args.get("end_date")
    limit = request.args.get("limit", type=int)
    if start:
        data = [d for d in data if d.get("Date", "") >= start]
    if end:
        data = [d for d in data if d.get("Date", "") <= end]
    if limit:
        data = data[-limit:] if limit > 0 else data[:limit]
    return jsonify({"prices": data, "count": len(data)})


@app.route("/api/events", methods=["GET"])
def api_events():
    """Event dataset."""
    events = load_events()
    return jsonify({"events": events, "count": len(events)})


@app.route("/api/change-point", methods=["GET"])
def api_change_point():
    """Change point model results."""
    cp = load_change_point()
    if cp is None:
        return jsonify({"error": "Change point results not yet computed. Run the Jupyter notebook first."}), 404
    return jsonify(cp)


@app.route("/api/summary", methods=["GET"])
def api_summary():
    """Combined summary for dashboard."""
    prices = load_prices()
    events = load_events()
    cp = load_change_point()
    return jsonify({
        "price_count": len(prices),
        "event_count": len(events),
        "change_point": cp,
        "price_range": {
            "min_date": prices[0]["Date"] if prices else None,
            "max_date": prices[-1]["Date"] if prices else None,
        } if prices else None,
    })


@app.route("/health", methods=["GET"])
def health():
    return jsonify({"status": "ok"})


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)

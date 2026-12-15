"""All filtering, medians and the verdict are done with pandas, never by the AI."""
import pandas as pd

REQUIRED = ["car_id", "brand", "model", "year", "km_driven", "fuel", "owners", "price_lakhs"]
NUMERIC = ["year", "km_driven", "owners", "price_lakhs"]

def load_csv(file):
    try:
        df = pd.read_csv(file)
    except Exception:
        raise ValueError("The file is empty or is not a valid CSV.")
    df.columns = df.columns.str.strip().str.lower()
    missing = [c for c in REQUIRED if c not in df.columns]
    if missing:
        raise ValueError("Missing columns: " + ", ".join(missing))
    df[NUMERIC] = df[NUMERIC].apply(pd.to_numeric, errors="coerce")
    total = len(df)
    df = df.dropna(subset=REQUIRED)
    df = df[(df["price_lakhs"] > 0) & (df["km_driven"] >= 0)].reset_index(drop=True)
    if df.empty:
        raise ValueError("The file has no valid rows.")
    return df, total - len(df)

def comparables(df, car):
    """Same model, within 2 years and 20,000 km, excluding the car itself."""
    same = lambda col: df[col].astype(str).str.strip().str.lower() == str(car[col]).strip().lower()
    return df[same("brand") & same("model")
              & ((df["year"] - car["year"]).abs() <= 2)
              & ((df["km_driven"] - car["km_driven"]).abs() <= 20000)
              & (df["car_id"] != car["car_id"])]

def verdict(price, comps):
    """Returns (verdict, median, percent difference)."""
    if len(comps) < 3:
        return "Not enough data", None, None
    median = round(float(comps["price_lakhs"].median()), 2)
    diff = round((price - median) / median * 100, 1)
    label = "High" if price > median * 1.10 + 1e-9 else "Low" if price < median * 0.90 - 1e-9 else "Fair"
    return label, median, diff

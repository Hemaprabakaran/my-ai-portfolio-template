import json, os
from datetime import date
import altair as alt
import pandas as pd
import streamlit as st
from dotenv import load_dotenv
from groq import Groq
from logic import load_csv, comparables, verdict

load_dotenv()
st.set_page_config(page_title="Used Car Price Insight Assistant", layout="wide")


st.markdown("""
<style>
:root {
    --back:    #FAF7FF;   /* Background - very light lavender */
    --box:     #FFFFFF;   /* Cards */
    --soft:    #EDE5FB;   /* Soft pastel lavender (main tint) */
    --softer:  #F5F0FD;   /* Even lighter lavender */
    --border:  #D8CBF2;   /* Borders */
    --line:    #9B7FD9;   /* Accent line */
    --accent:  #4A2C85;   /* Title and button text */
    --heading: #6B47B8;   /* Section headings */
    --text:    #2E2640;   /* Normal text */
}

/* Plain clean background */
.stApp {
    background-color: var(--back);
    color: var(--text);
}
header[data-testid="stHeader"] { background: transparent; }
.block-container { padding-top: 4.5rem; }
.stApp p, .stApp label, .stApp li, .stApp span,
[data-testid="stCaptionContainer"] { color: var(--text); }

/* Title banner - static soft gradient, no animation */
.stApp h1 {
    background: linear-gradient(135deg, var(--soft), #FFFFFF 55%, var(--soft));
    border: 1px solid var(--border);
    border-bottom: 5px solid var(--line);
    border-radius: 14px;
    padding: 18px 24px;
    text-align: center;
    box-shadow: 0 6px 18px rgba(74, 44, 133, .12);
}
.stApp h1, .stApp h1 * {
    color: var(--accent) !important;
}

/* Section headings */
.stApp h2, .stApp h3 {
    color: var(--heading) !important;
    font-weight: 700;
    background: linear-gradient(90deg, var(--soft), transparent);
    border-left: 5px solid var(--line);
    border-radius: 6px;
    padding: 6px 12px;
    margin-top: 18px;
}

/* Buttons - soft lavender, dark purple text */
.stButton > button,
[data-testid="stFileUploader"] button {
    background: linear-gradient(135deg, var(--soft), var(--softer));
    border: 1px solid var(--border);
    border-radius: 999px;
    font-weight: 600;
    padding: 6px 22px;
    box-shadow: 0 2px 8px rgba(74, 44, 133, .12);
    transition: all .2s ease;
}
.stButton > button, .stButton > button *,
[data-testid="stFileUploader"] button,
[data-testid="stFileUploader"] button * {
    color: var(--accent) !important;
    fill: var(--accent) !important;
}
.stButton > button:hover,
[data-testid="stFileUploader"] button:hover {
    background: var(--soft);
    border: 1px solid var(--line);
    box-shadow: 0 4px 14px rgba(155, 127, 217, .35);
    transform: translateY(-1px);
}

/* File uploader */
[data-testid="stFileUploader"] section {
    background: linear-gradient(135deg, var(--softer), #FFFFFF);
    border: 2px dashed var(--border);
    border-radius: 14px;
}
[data-testid="stFileUploader"] section * { color: var(--text); }

/* Uploaded file chip */
[data-testid="stFileUploaderFile"],
[data-testid="stFileUploaderFile"] > div {
    background: var(--soft) !important;
    border-radius: 8px;
}
[data-testid="stFileUploaderFileName"] { color: var(--accent) !important; font-weight: 600; }
[data-testid="stFileUploaderFile"] small { color: var(--text) !important; }

/* Dropdown */
div[data-baseweb="select"] > div {
    background-color: var(--box);
    border: 1px solid var(--border);
    border-radius: 10px;
    color: var(--text);
}
div[data-baseweb="popover"] ul { background-color: var(--box); }

/* Verdict card */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: linear-gradient(135deg, #FFFFFF, var(--softer));
    border: 1px solid var(--border) !important;
    border-top: 5px solid var(--line) !important;
    border-radius: 14px;
    box-shadow: 0 4px 16px rgba(74, 44, 133, .10);
}

/* Metrics */
[data-testid="stMetric"] {
    background: linear-gradient(135deg, #FFFFFF, var(--softer));
    border: 1px solid var(--border);
    border-left: 5px solid var(--line);
    border-radius: 12px;
    padding: 12px 16px;
    box-shadow: 0 3px 10px rgba(74, 44, 133, .08);
}
[data-testid="stMetricLabel"], [data-testid="stMetricLabel"] * { color: var(--heading) !important; font-weight: 600; }
[data-testid="stMetricValue"], [data-testid="stMetricValue"] * { color: var(--accent) !important; font-weight: 800; }

/* Tables */
[data-testid="stDataFrame"] {
    background: var(--box);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 6px;
    box-shadow: 0 4px 16px rgba(74, 44, 133, .10);
}
[data-testid="stDataFrame"] > div { border-radius: 10px; overflow: hidden; }

/* Chart */
[data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"] {
    background-color: var(--box);
    border: 1px solid var(--border);
    border-radius: 14px;
    padding: 10px;
    box-shadow: 0 3px 12px rgba(74, 44, 133, .08);
}

/* Alerts */
[data-testid="stAlert"] {
    background-color: var(--softer);
    border: 1px solid var(--border);
    border-radius: 12px;
}
</style>
""", unsafe_allow_html=True)


st.title("Used Car Price Insight Assistant")


#st.caption("This is an estimate based on the uploaded data, not a professional valuation. "
           #"The data does not show the car's condition.")

def get_setting(name, default=None):
    try:
        if name in st.secrets:
            return st.secrets[name]
    except Exception:
        pass
    return os.getenv(name, default)

def ask_ai(payload):
    key = get_setting("GROQ_API_KEY")
    if not key:
        raise ValueError("GROQ_API_KEY not found in .env or Streamlit Secrets.")
    path = os.path.join(os.path.dirname(__file__), "prompts", "insight.txt")
    with open(path, encoding="utf-8") as f:
        system = f.read()
    res = Groq(api_key=key).chat.completions.create(
        model=get_setting("GROQ_MODEL", "openai/gpt-oss-20b"),
        temperature=0,
        response_format={"type": "json_object"},
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": json.dumps(payload)}],
    )
    data = json.loads(res.choices[0].message.content or "")
    ok = (isinstance(data, dict) and isinstance(data.get("explanation"), str)
          and isinstance(data.get("checklist"), list) and data["checklist"]
          and isinstance(data.get("negotiation_points"), list)
          and len(data["negotiation_points"]) >= 3)
    if not ok:
        raise ValueError("AI returned incomplete output. Please try again.")
    return data

file = st.file_uploader("Upload used_cars.csv", type=["csv"])
if file is None:
    st.stop()
try:
    df, skipped = load_csv(file)
except ValueError as e:
    st.error(str(e))
    st.stop()
if skipped:
    st.warning(f"{skipped} row(s) with missing or invalid values were skipped.")

st.subheader("Dataset Preview")
st.dataframe(df, hide_index=True)

labels = {i: f"{r.car_id} | {r.brand} {r.model} | {int(r.year)} | {int(r.km_driven):,} km | Rs {r.price_lakhs} L"
          for i, r in enumerate(df.itertuples())}
idx = st.selectbox("Pick a car", list(labels), format_func=labels.get)
car = df.iloc[idx]
comps = comparables(df, car)
label, median, diff = verdict(car["price_lakhs"], comps)

st.subheader("Verdict")
with st.container(border=True):
    a, b, c = st.columns(3)
    a.metric("Verdict", label)
    b.metric("Asking price", f"Rs {car['price_lakhs']} L")
    c.metric("Comparable median", "-" if median is None else f"Rs {median} L",
             None if diff is None else f"{diff:+}%", delta_color="inverse")
    st.write(f"Comparable cars found: {len(comps)}")
    if label == "Not enough data":
        st.info("At least 3 comparable cars are needed for a verdict.")

st.subheader("Comparable cars")
if comps.empty:
    st.write("No comparable cars found.")
else:
    st.dataframe(comps, hide_index=True)

st.subheader("Price position")
chart = pd.concat([comps.assign(type="Comparable"), df.iloc[[idx]].assign(type="Selected car")])
bars = alt.Chart(chart).mark_bar().encode(
    x=alt.X("car_id:N", sort="y", title="Car ID"),
    y=alt.Y("price_lakhs:Q", title="Price (lakhs)"),
    color="type:N", tooltip=["car_id", "year", "km_driven", "price_lakhs"])
if median is not None:
    bars += alt.Chart(pd.DataFrame({"m": [median]})).mark_rule(strokeDash=[6, 4]).encode(y="m:Q")
    st.caption("Dashed line = comparable median")
st.altair_chart(bars, use_container_width=True)


# one result per file + car, so an old answer is never shown for a new car
key = f"{file.file_id}-{idx}"
if st.button("Get AI insight"):
    payload = {
        "car": {"brand": str(car["brand"]), "model": str(car["model"]), "fuel": str(car["fuel"]),
                "age_years": int(date.today().year - car["year"]), "km_driven": int(car["km_driven"]),
                "owners": int(car["owners"]), "asking_price_lakhs": float(car["price_lakhs"])},
        "verdict": label, "comparable_count": len(comps), "median_price_lakhs": median,
        "difference_percent": diff,
    }
    try:
        with st.spinner("Asking AI..."):
            st.session_state[key] = ask_ai(payload)
    except json.JSONDecodeError:
        st.error("AI returned invalid JSON. Please try again.")
    except Exception as e:
        st.error(f"AI request failed: {e}")

if key in st.session_state:
    out = st.session_state[key]
    st.subheader("Explanation")
    st.write(out["explanation"])
    st.subheader("Pre-purchase checklist")
    for item in out["checklist"]:
        st.markdown(f"- {item}")
    st.subheader("Negotiation points")
    for n, point in enumerate(out["negotiation_points"][:3], 1):
        st.markdown(f"{n}. {point}")

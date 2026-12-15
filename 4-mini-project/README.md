# 🚗 Used Car Price Insight Assistant

> A Streamlit app that helps a buyer judge whether a used car's asking price is **Fair, High or Low** by comparing it with similar cars. The verdict comes from a **pandas rule**; the AI only explains it.

**🔗 Live app:** https://my-ai-portfolio-template-ueirg5hgjdq2t8yxyax8ds.streamlit.app/

**Assignment:** AI-27 · Generative AI Mini-Project · T.I.M.E. Placement Training Programme
**Tech stack:** Streamlit · Pandas · Altair · Groq API

---

## 📌 Table of Contents

1. [Problem and Dataset Source](#1-problem-and-dataset-source)
2. [Features](#2-features)
3. [AI Workflow and Prompts](#3-ai-workflow-and-prompts)
4. [Model Used](#4-model-used)
5. [Project Structure](#5-project-structure)
6. [Run Locally](#6-run-locally)
7. [Deployment](#7-deployment)
8. [Test Results](#8-test-results)
9. [Improvement and Re-test](#9-improvement-and-re-test)
10. [Responsible AI Checks](#10-responsible-ai-checks)
11. [Live App Link](#11-live-app-link)

---

## 1. Problem and Dataset Source

Buying a used car, it is hard to know if the seller's asking price is reasonable. This app compares the selected car with **similar cars in the dataset** and gives a clear, data-backed verdict, plus a pre-purchase checklist and negotiation points.

**Dataset:** `data/used_cars.csv`: **180 rows, synthetic data** (generated for this project; no real or personal data).

| Column | Description |
|---|---|
| `car_id` | Unique ID |
| `brand` | Brand (6 brands) |
| `model` | Model (9 models) |
| `year` | Manufacturing year (2018 to 2022) |
| `km_driven` | Kilometres driven |
| `fuel` | Petrol / Diesel / CNG / EV |
| `owners` | Number of owners |
| `price_lakhs` | Asking price in lakhs |

---

## 2. Features

- **CSV upload and validation:** `st.file_uploader` with a preview using `st.dataframe`. A clear error is shown for an empty file, wrong columns, or a file with no valid rows. Rows with missing or invalid values are skipped, and the number skipped is shown.
- **Comparable cars (pandas):** same brand and model, within **±2 years** and **±20,000 km**, excluding the car itself.
- **Rule-based verdict (pandas):** compared with the **median** price of the comparables.
- **Verdict card:** verdict, asking price, comparable median, % difference, and number of comparables.
- **Comparable cars table** and a **price position chart** (Altair bars with a dashed median line).
- **AI insight (Groq):** explanation, pre-purchase checklist (by fuel type and age), and exactly 3 negotiation points.
- **Error handling:** missing API key, API failure and invalid or incomplete AI output all show clear messages in the UI.

---

## 3. AI Workflow and Prompts

```
 Upload CSV ──► pandas validates ──► Pick a car
                                         │
                      pandas finds comparables + median
                                         │
                    pandas rule decides the verdict (±10%)
                                         │
              < 3 comparables ──► "Not enough data" (no verdict)
                                         │
        Only a small summary (not the CSV) is sent to Groq
                                         │
      AI returns JSON: explanation, checklist, 3 negotiation points
                                         │
                      App validates JSON ──► shows result
```

### The verdict rule (pandas, not AI)

| Condition | Verdict |
|---|---|
| Fewer than 3 comparables | **Not enough data** |
| Price > median × 1.10 | **High** |
| Price < median × 0.90 | **Low** |
| Otherwise (within ±10% of the median) | **Fair** |

### What is sent to the AI

Only the fields the prompt needs: the car's brand, model, fuel, age, km, owners and asking price, plus the verdict, comparable count, median and % difference (all **already computed by pandas**). The full CSV is **never** sent.

### Prompts

All prompts are in the [`prompts/`](prompts/) folder:

| File | Purpose |
|---|---|
| `prompts/insight.txt` | System prompt that makes the AI return JSON with the explanation, checklist and negotiation points |

Key prompt rules: *explain the verdict, never change it · use only the given numbers, never calculate · never claim the car's condition · say it is an estimate, not a valuation · if "Not enough data", do not call the price fair, high or low.*

---

## 4. Model Used

**`openai/gpt-oss-20b`** via the **Groq API** (`temperature = 0`, JSON output mode).
The model can be changed with the `GROQ_MODEL` setting.

---

## 5. Project Structure

```
├── app.py                # Streamlit UI and Groq call
├── logic.py              # CSV validation, comparables, verdict (pandas only)
├── requirements.txt
├── .env.example          # Template only, no real key
├── .gitignore            # Keeps .env and secrets.toml out of Git
├── data/
│   └── used_cars.csv     # Sample dataset (180 synthetic rows)
├── prompts/
│   └── insight.txt       # AI prompt
├── test-log.md           # Test inputs and pass / fail
└── README.md
```

---

## 6. Run Locally

```bash
# 1. Clone the repo and open the folder
git clone <your-repo-url>
cd <your-repo-folder>

# 2. Install dependencies
pip install -r requirements.txt

# 3. Add your Groq API key
cp .env.example .env
# open .env and set GROQ_API_KEY=your_key_here

# 4. Run
streamlit run app.py
```

Then upload `data/used_cars.csv` in the app.

> The API key is read from `st.secrets` or `.env`. It is **never** hard-coded or committed.

---

## 7. Deployment

Deployed on **Streamlit Community Cloud**.

- The `GROQ_API_KEY` is stored in the app's **Secrets** settings, not in the code.
- The app runs end-to-end on the sample CSV in `data/`.

---

## 8. Test Results

Full details are in [`test-log.md`](test-log.md).

| # | Test input | Expected | Result |
|---|---|---|---|
| 1 | Empty file | Clear error | ✅ Pass |
| 2 | Wrong columns | Missing-columns error | ✅ Pass |
| 3 | Headers only | "No valid rows" error | ✅ Pass |
| 4 | Price within 10% above median | Fair | ✅ Pass |
| 5 | Price more than 10% above median | High | ✅ Pass |
| 6 | Price more than 10% below median | Low | ✅ Pass |
| 7 | Rare model (C179, Octavia) | Not enough data | ✅ Pass |
| 8 | 0 km car (C180) | No crash, Not enough data | ✅ Pass |
| 9 | Get AI insight for a car | Explanation, checklist, 3 points | ✅ Pass |
| 10 | Wrong API key | Clear error in UI | ✅ Pass |
| 11 | AI insight for C179 | No Fair / High / Low claim | ✅ Pass |

**Summary:** 11 / 11 tests passed, including both required edge cases (a rare model with no comparables, and a car with 0 km driven).

---

## 9. Improvement and Re-test

**Prompt change made (ONE):** _<write the exact change you made to `prompts/insight.txt`>_

**Why:** _<what problem you saw before the change>_

**Re-test result:** _<what changed after re-testing, and honestly whether it helped or not>_

---

## 10. Responsible AI Checks

- **Estimate, not a valuation:** shown clearly at the top of the app and required in every AI answer.
- **No claims about car condition:** the data does not show it; the AI only suggests things to *check*.
- **Verdict is rule-based:** Fair / High / Low comes from pandas (±10% of median), never from the AI.
- **Honest low-data handling:** with fewer than 3 comparables the app shows *Not enough data* instead of guessing.
- **Numbers by pandas only:** counts, medians and filters are never calculated by the LLM.
- **Minimal data to the AI:** only a small summary is sent, never the whole CSV.
- **No real personal or confidential data:** the dataset is synthetic.
- **No secrets in the repo:** the API key lives in `.env` / Streamlit Secrets only.

---

## 11. Live App Link

👉 **https://my-ai-portfolio-template-ueirg5hgjdq2t8yxyax8ds.streamlit.app/**

---

*Built as part of the T.I.M.E. Placement Training Programme (Generative AI, AI-27).*

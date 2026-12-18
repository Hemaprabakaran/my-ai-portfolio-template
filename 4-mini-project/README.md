# 🚗 Used Car Price Insight Assistant

> A Streamlit application that helps buyers understand whether a used car's asking price is **Fair, High or Low** by comparing it with similar cars. The verdict is calculated using **pandas**, while AI provides explanations and useful insights.

T.I.M.E. Generative AI Mini-Project **AI-27**

<p align="center">
  <a href="https://used-car-price-insight-assistant.streamlit.app/">
    <img src="https://img.shields.io/badge/Live_Demo-Streamlit-FF4B4B?logo=streamlit&logoColor=white" alt="Live Demo">
  </a>
  <img src="https://img.shields.io/badge/Python-3.x-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/Data_Analysis-Pandas-150458?logo=pandas&logoColor=white" alt="Pandas">
  <img src="https://img.shields.io/badge/LLM-Groq-F55036" alt="Groq">
</p>

**Live app:** [https://used-car-price-insight-assistant.streamlit.app/](https://used-car-price-insight-assistant.streamlit.app/)

---

## About me

| | |
|---|---|
| **Name** | Hema P |
| **Degree** | B.E. Computer Science and Engineering |
| **College** | Sathyabama Institute of Science and Technology, Chennai |
| **Course** | Generative AI Placement Training Programme, T.I.M.E. |
| **Project** | Individual AI Mini-Project AI-27: Used Car Price Insight Assistant |

---

## Skills Learned

- **Prompt Engineering:** Designing effective prompts to generate structured AI responses.
- **Working with LLM APIs:** Integrating Groq API and handling AI responses and errors.
- **Python and Pandas:** Processing datasets, filtering comparable cars and calculating median prices.
- **Streamlit:** Developing an interactive web application with CSV upload and data visualisation.
- **Data Analysis:** Analysing car details and comparing used car prices.
- **AI Integration:** Combining rule-based calculations with AI-generated explanations.
- **Responsible AI:** Ensuring AI explains results without changing the calculated price verdict.
- **Testing and Debugging:** Testing different inputs, handling edge cases and fixing errors.
- **Git and GitHub:** Managing project files and maintaining version control.
- **Deployment:** Deploying the application using Streamlit Community Cloud.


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
| `prompts/insight.txt` | **Main system prompt used by the app.** Makes the AI return JSON with the explanation, checklist and negotiation points |
| `prompts/explanation.txt` | Prompt template: explains the pandas verdict in simple words (before / after / score) |
| `prompts/checklist.txt` | Prompt template: pre-purchase checklist for the selected car (before / after / score) |
| `prompts/negotiation.txt` | Prompt template: exactly 3 negotiation points based on the verdict (before / after / score) |
| `prompts/output_rules.txt` | Prompt template: JSON-only output rules so the app can read the reply (before / after / score) |

The app reads only `insight.txt`. The other four files document the prompt design, each with a weak version (before), the final version (after) and a score out of 10.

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
│   ├── insight.txt       # AI prompt used by the app
│   ├── explanation.txt   # Prompt template with before / after / score
│   ├── checklist.txt     # Prompt template with before / after / score
│   ├── negotiation.txt   # Prompt template with before / after / score
│   └── output_rules.txt  # Prompt template with before / after / score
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

**Prompt change made (ONE):** In `prompts/insight.txt` I added one rule: "If the verdict is Low, do not suggest asking for a discount; suggest checking why the price is low. If High, suggest asking for a lower price."

**Why:** Before the change, for car C040 (Tata Tiago EV, asking Rs 6.24 L, 10.2% below the comparable median of Rs 6.95 L, verdict Low), the AI negotiation points did not match the verdict. It said to "bring the price closer to the median" and to use the 10.2% difference as leverage for a discount, even though the price was already below the median.

**Re-test result:** After the change I tested C040 again. The negotiation points now suggest checking the car instead of asking for a discount: request a detailed battery health report, ask for recent service records, and verify the remaining warranty coverage. The mismatch with the Low verdict is gone, so it helped. One small issue remains: the explanation still uses the words "low valuation" and does not say clearly that this is an estimate, not a valuation, which can be improved in a future prompt change.

---

## 10. Responsible AI Checks

- **Estimate, not a valuation:** the AI prompt asks for this wording in every answer, but the model does not always follow it (see section 9).
- **No claims about car condition:** the data does not show it; the AI only suggests things to *check*.
- **Verdict is rule-based:** Fair / High / Low comes from pandas (±10% of median), never from the AI.
- **Honest low-data handling:** with fewer than 3 comparables the app shows *Not enough data* instead of guessing.
- **Numbers by pandas only:** counts, medians and filters are never calculated by the LLM.
- **Minimal data to the AI:** only a small summary is sent, never the whole CSV.
- **No real personal or confidential data:** the dataset is synthetic.
- **No secrets in the repo:** the API key lives in `.env` / Streamlit Secrets only.
  
---

## 11. Live App Link

👉 **https://used-car-price-insight-assistant.streamlit.app/**

---

<p align="center">Built by <b>Hema P</b> · B.E. CSE, Sathyabama Institute of Science and Technology</p>

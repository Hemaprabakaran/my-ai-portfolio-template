# Used Car Price Insight Assistant (AI-27)
## Problem and dataset source
Helps a buyer judge whether a used car's asking price is fair.
Dataset: data/used_cars.csv, 180 synthetic rows.
## AI workflow and prompts
1. pandas finds comparables (same model, +/-2 years, +/-20,000 km) and the median.
2. A pandas rule (+/-10%) gives Fair / High / Low; under 3 comparables = Not enough data.
3. Groq explains it and writes a checklist and 3 negotiation points (prompts/insight.txt).
## Model used
openai/gpt-oss-20b (Groq)
## Run
pip install -r requirements.txt
streamlit run app.py
## Test results
See test-log.md
## Improvement and re-test
(Write the ONE prompt change you made and whether it helped)
## Responsible AI checks
Estimate only, not a valuation; no claims about car condition; synthetic data; API key not committed.
## Live app link
(paste your Streamlit link)

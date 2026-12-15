# Test log
Tests 1-8 check the pandas logic (logic.py). Re-run them on your laptop before submitting.
| # | Input | Expected | Result |
|---|---|---|---|
| 1 | Empty file | Clear error | Pass |
| 2 | Wrong columns | Missing-columns error | Pass |
| 3 | Headers only | No valid rows error | Pass |
| 4 | Price 10% above median | Fair | Pass |
| 5 | Price more than 10% above median | High | Pass |
| 6 | Price more than 10% below median | Low | Pass |
| 7 | Rare model (C179) | Not enough data | Pass |
| 8 | 0 km car (C180) | No crash, Not enough data | Pass |
| 9 | Get AI insight for a car | Explanation, checklist, 3 points | (run and fill) |
| 10 | Wrong API key | Clear error in UI | (run and fill) |
| 11 | AI insight for C179 | No Fair/High/Low claim | (run and fill) |

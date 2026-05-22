# Employee Promotion Predictor

A Streamlit web app that demonstrates ML model deployment best practices, built as a teaching demo for Digital Skola mentees.

## Overview

This app lets HR teams predict whether an employee is likely to receive a promotion, using a pre-trained Gradient Boosting classifier. It also includes an employee profile viewer with HR assessment scores.

## Pages

| Page | Description |
|---|---|
| **Home** | App overview, feature reference table, and usage guide |
| **Prediction** | Interactive form to predict promotion likelihood for any employee profile |
| **Employee Profiles** | Browse all employees, view individual profile cards, assessment breakdowns, and run ML prediction per employee |

## Project Structure

```
├── app.py               # Main entry point, page routing
├── ml_app.py            # Prediction form and model inference
├── profile_app.py       # Employee profile cards and assessment view
├── model_grad.pkl       # Pre-trained Gradient Boosting model
├── employees.csv        # Fake HR assessment dataset (40 employees)
└── pyproject.toml       # Project dependencies
```

## Features

- **Promotion Prediction** — Gradient Boosting model predicts promotion probability from 11 employee features
- **Promotion Likelihood gauge** — Circular SVG gauge with 3-tier dynamic colour:
  - 🟢 > 80% — Highly Likely
  - 🟡 55–80% — Moderate Chance
  - 🔴 < 55% — Low Likelihood
- **Employee Profile Card** — Avatar, role stats, and key info rendered via `components.html` for proper SVG support
- **Assessment Breakdown** — Horizontal score bars for Performance, Technical, Leadership, Potential, and Avg Training Score
- **Model best practices** — `@st.cache_resource` for model loading, named-column `pd.DataFrame` input to match training schema and suppress sklearn warnings

## ML Model

| Detail | Value |
|---|---|
| Algorithm | Gradient Boosting Classifier |
| File | `model_grad.pkl` |
| Input features | 11 (department, region, education, gender, recruitment channel, no. of trainings, age, previous year rating, length of service, awards won, avg training score) |
| Output | Binary (0 = Not Promoted, 1 = Promoted) + class probabilities |
| Training data | [Human Capital dataset](https://raw.githubusercontent.com/densaiko/data_science_learning/main/dataset/Human%20Capital.csv) |

## Dataset (`employees.csv`)

40 fake employees split across three promotion likelihood tiers for demonstration:

| Tier | Employees | Typical Profile |
|---|---|---|
| High (>80%) | E011–E020 | Rating 5, award winner, avg training score 86–96 |
| Moderate (55–80%) | E021–E030 | Rating 3–4, avg training score 64–74 |
| Low (<55%) | E031–E040 | Rating 1–2, no award, avg training score 40–55 |

## Requirements

- Python 3.10
- See `pyproject.toml` for full dependency list

## Running the App

```bash
# Install dependencies
pip install -r requirements.txt   # or: uv sync

# Start the app
streamlit run app.py
```

## Best Practices Demonstrated

1. **Named DataFrame input** — model receives `pd.DataFrame` with column names matching training schema, eliminating sklearn feature-name warnings
2. **Cached model loading** — `@st.cache_resource` ensures the model is loaded once per session, not on every interaction
3. **Encoding maps built from source lists** — no duplicated magic strings across encode and decode logic
4. **Separation of concerns** — routing in `app.py`, ML logic in `ml_app.py`, profile UI in `profile_app.py`
5. **No debug output** — raw `st.write()` dumps removed from the inference path

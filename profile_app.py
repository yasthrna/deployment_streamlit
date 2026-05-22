import streamlit as st
import streamlit.components.v1 as components
import pandas as pd
from ml_app import load_model, DEP_ENC, REG_ENC, EDU_ENC, GEN_ENC, REC_ENC

FEATURE_COLS = [
    'department', 'region', 'education', 'gender', 'recruitment_channel',
    'no_of_trainings', 'age', 'previous_year_rating', 'length_of_service',
    'awards_won', 'avg_training_score',
]


@st.cache_data
def load_employees():
    return pd.read_csv("employees.csv")


def encode_employee(emp):
    return [
        DEP_ENC[emp['department']],
        REG_ENC[emp['region']],
        EDU_ENC[emp['education']],
        GEN_ENC[emp['gender']],
        REC_ENC[emp['recruitment_channel']],
        int(emp['no_of_trainings']),
        int(emp['age']),
        int(emp['previous_year_rating']),
        int(emp['length_of_service']),
        int(emp['awards_won']),
        int(emp['avg_training_score']),
    ]


def build_profile_card_html(emp: pd.Series) -> str:
    initials = "".join(w[0] for w in str(emp['name']).split()[:2]).upper()
    awards_label = "Yes" if int(emp['awards_won']) == 1 else "No"
    region_label = str(emp['region']).replace('_', ' ').title()

    return f"""<!DOCTYPE html>
<html><head><style>
* {{ box-sizing: border-box; margin: 0; padding: 0;
     font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
body {{ background: transparent; padding: 2px 0; }}
.card {{
  background: white; border-radius: 16px;
  padding: 22px 24px; box-shadow: 0 2px 12px rgba(0,0,0,0.09);
  display: flex; flex-direction: column; align-items: center;
  text-align: center; gap: 10px;
}}
.avatar {{
  width: 72px; height: 72px; border-radius: 50%;
  background: linear-gradient(135deg, #6c63ff, #48cae4);
  display: flex; align-items: center; justify-content: center;
  font-size: 26px; font-weight: 700; color: white;
}}
.name {{ font-size: 20px; font-weight: 700; color: #1a1a2e; }}
.role {{ font-size: 13px; color: #6b7280; margin-top: 3px; }}
.dept {{ font-size: 12px; color: #9ca3af; margin-top: 1px; }}
.meta {{ font-size: 12px; color: #9ca3af; }}
.stats {{ display: flex; gap: 10px; width: 100%; margin-top: 6px; }}
.stat {{
  flex: 1; border-radius: 10px; padding: 12px 8px; text-align: center;
}}
.stat-v {{ font-size: 22px; font-weight: 700; color: white; }}
.stat-l {{ font-size: 10px; color: rgba(255,255,255,0.85); margin-top: 2px; }}
</style></head><body>
<div class="card">
  <div class="avatar">{initials}</div>
  <div>
    <div class="name">{emp['name']}</div>
    <div class="role">{emp['position']}</div>
    <div class="dept">{emp['department']} &middot; {region_label}</div>
  </div>
  <div class="meta">
    Age {emp['age']} &middot; {emp['gender']} &middot; {emp['education']}
    &nbsp;|&nbsp; &#127941; Award: <strong>{awards_label}</strong>
    &nbsp;|&nbsp; &#128229; {emp['recruitment_channel']}
  </div>
  <div class="stats">
    <div class="stat" style="background:#48cae4;">
      <div class="stat-v">{emp['no_of_trainings']}</div>
      <div class="stat-l">Trainings</div>
    </div>
    <div class="stat" style="background:#6c63ff;">
      <div class="stat-v">{emp['previous_year_rating']}</div>
      <div class="stat-l">Rating</div>
    </div>
    <div class="stat" style="background:#f4a261;">
      <div class="stat-v">{emp['length_of_service']}</div>
      <div class="stat-l">Yrs Service</div>
    </div>
    <div class="stat" style="background:#2ec4b6;">
      <div class="stat-v">{emp['avg_training_score']}</div>
      <div class="stat-l">Avg Score</div>
    </div>
  </div>
</div>
</body></html>"""


def build_promo_gauge_html(promoted_pct: float, emp_name: str) -> str:
    value = int(promoted_pct)
    if value > 80:
        gradient = "linear-gradient(135deg, #11998e, #38ef7d)"
        shadow   = "rgba(17,153,142,0.30)"
        label    = "Highly Likely"
    elif value >= 55:
        gradient = "linear-gradient(135deg, #f7971e, #ffd200)"
        shadow   = "rgba(247,151,30,0.30)"
        label    = "Moderate Chance"
    else:
        gradient = "linear-gradient(135deg, #c0392b, #e74c3c)"
        shadow   = "rgba(192,57,43,0.30)"
        label    = "Low Likelihood"

    radius = 36
    circ = 2 * 3.14159265 * radius
    fill = circ * value / 100
    gap = circ - fill

    return f"""<!DOCTYPE html>
<html><head><style>
* {{ box-sizing: border-box; margin: 0; padding: 0;
     font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', sans-serif; }}
body {{ background: transparent; padding: 2px 0; }}
.card {{
  background: {gradient};
  border-radius: 16px; padding: 22px 20px;
  box-shadow: 0 4px 18px {shadow};
  display: flex; flex-direction: column; align-items: center;
  color: white; text-align: center; gap: 6px;
}}
h3 {{ font-size: 15px; font-weight: 700; }}
p  {{ font-size: 11px; opacity: 0.80; }}
.verdict {{ font-size: 13px; font-weight: 600; margin-top: 8px;
            background: rgba(255,255,255,0.20); border-radius: 20px;
            padding: 4px 14px; }}
</style></head><body>
<div class="card">
  <h3>Promotion Likelihood</h3>
  <p>{emp_name}</p>
  <svg width="100" height="100" viewBox="0 0 100 100">
    <circle cx="50" cy="50" r="{radius}" fill="none"
      stroke="rgba(255,255,255,0.25)" stroke-width="10"/>
    <circle cx="50" cy="50" r="{radius}" fill="none" stroke="white"
      stroke-width="10"
      stroke-dasharray="{fill:.1f} {gap:.1f}"
      stroke-linecap="round"
      transform="rotate(-90 50 50)"/>
    <text x="50" y="46" text-anchor="middle"
      font-size="19" font-weight="bold" fill="white">{value}%</text>
    <text x="50" y="62" text-anchor="middle"
      font-size="9" fill="rgba(255,255,255,0.75)">probability</text>
  </svg>
  <div class="verdict">{label}</div>
</div>
</body></html>"""


def score_bar(label: str, value: int, color: str) -> None:
    st.markdown(
        f"""<div style="margin-bottom:12px;">
          <div style="display:flex;justify-content:space-between;margin-bottom:5px;">
            <span style="font-size:13px;color:#aab;">{label}</span>
            <span style="font-size:13px;font-weight:600;color:{color};">{value}</span>
          </div>
          <div style="background:rgba(255,255,255,0.08);border-radius:6px;height:8px;">
            <div style="background:{color};width:{value}%;height:8px;
                        border-radius:6px;"></div>
          </div>
        </div>""",
        unsafe_allow_html=True,
    )


def run_profile_app():
    st.title("Employee Profiles")
    st.caption("HR assessment records and promotion outlook for all employees.")
    st.divider()

    df = load_employees()

    # ── All Employees (collapsible) ────────────────────────────────────────────
    with st.expander("All Employees", expanded=False):
        display_cols = [
            "name", "position", "department", "age", "gender",
            "previous_year_rating", "avg_training_score",
        ]
        st.dataframe(
            df[display_cols].rename(columns={
                "name": "Name", "position": "Position", "department": "Department",
                "age": "Age", "gender": "Gender", "previous_year_rating": "Rating",
                "avg_training_score": "Avg Train Score",
            }),
            width='stretch',
            hide_index=True,
        )

    st.markdown("<br>", unsafe_allow_html=True)

    # ── Employee selector ──────────────────────────────────────────────────────
    selected_name = st.selectbox(
        "Select Employee",
        df["name"].tolist(),
        format_func=lambda n: (
            f"{n}  —  {df.loc[df['name'] == n, 'position'].values[0]}, "
            f"{df.loc[df['name'] == n, 'department'].values[0]}"
        ),
    )

    emp = df[df["name"] == selected_name].iloc[0]

    # ── Profile card (left card only, full width) ──────────────────────────────
    components.html(build_profile_card_html(emp), height=290)

    # ── Assessment breakdown ───────────────────────────────────────────────────
    st.subheader("Assessment Breakdown")

    c1, c2 = st.columns(2)
    with c1:
        score_bar("Performance Score", int(emp["performance_score"]), "#6c63ff")
        score_bar("Technical Score",   int(emp["technical_score"]),   "#48cae4")
    with c2:
        score_bar("Leadership Score",  int(emp["leadership_score"]),  "#f4a261")
        score_bar("Potential Score",   int(emp["potential_score"]),   "#2ec4b6")
    score_bar("Avg Training Score", int(emp["avg_training_score"]), "#e63946")

    # ── Promotion prediction ───────────────────────────────────────────────────
    st.divider()
    st.subheader("Promotion Prediction")
    st.caption("ML model output based on this employee's profile data.")

    if st.button("Run Prediction", type="primary", width='stretch'):
        encoded = encode_employee(emp)
        model = load_model()
        input_df = pd.DataFrame([encoded], columns=FEATURE_COLS)
        prediction = model.predict(input_df)[0]
        proba = model.predict_proba(input_df)[0]

        promoted_pct = round(proba[1] * 100, 1)
        not_promoted_pct = round(proba[0] * 100, 1)

        if prediction == 1:
            st.success(f"**Promoted** — {emp['name']} is likely to receive a promotion.")
        else:
            st.warning(f"**Not Promoted** — {emp['name']} is unlikely to receive a promotion.")

        col_a, col_b = st.columns([2, 3])
        with col_a:
            st.metric("Promotion Probability", f"{promoted_pct}%")
            st.metric("Not Promoted Probability", f"{not_promoted_pct}%")
        with col_b:
            components.html(
                build_promo_gauge_html(promoted_pct, emp['name']),
                height=260,
            )

"""EFPIP Fraud Risk Scorer: a Streamlit demo of the corrected 16-feature fraud model."""
import json
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import streamlit as st

HERE = Path(__file__).parent
REPO = "https://github.com/ANTO-ABRAHAM-AJ/Enterprise_FinTech_Payment_Intelligence_Platform"
GLOBAL_SHAP = HERE.parent / "04_Machine_Learning" / "images" / "shap_corrected_01_global_feature_importance.png"

st.set_page_config(page_title="EFPIP Fraud Risk Scorer", page_icon="🛡️", layout="wide")

# ------------------------------------------------------------------ style
st.markdown("""
<style>
.block-container {padding-top: 3.6rem; max-width: 1150px;}
.hero {padding: 1.4rem 1.6rem; border-radius: 14px; margin-bottom: 1.2rem;
       background: linear-gradient(135deg, #14213d 0%, #1b2a4a 55%, #22335a 100%);
       border: 1px solid #2c3e66;}
.hero h1 {margin: 0; font-size: 1.9rem; color: #f4f6fb;}
.hero p {margin: .4rem 0 0; color: #b8c2d9; font-size: .98rem;}
.chip {display: inline-block; padding: .18rem .6rem; margin: .6rem .35rem 0 0; border-radius: 999px;
       background: #263659; color: #cfd8ee; font-size: .78rem; border: 1px solid #34487a;}
.kpi {background: #161f33; border: 1px solid #27344f; border-radius: 12px; padding: .9rem 1rem;}
.kpi .v {font-size: 1.55rem; font-weight: 700; color: #f4f6fb;}
.kpi .l {font-size: .8rem; color: #93a0bd; text-transform: uppercase; letter-spacing: .04em;}
.card {background: #161f33; border: 1px solid #27344f; border-radius: 14px; padding: 1.2rem 1.3rem;}
.score {font-size: 3rem; font-weight: 800; line-height: 1; color: #f4f6fb;}
.gauge {position: relative; height: 14px; border-radius: 999px; margin: 1rem 0 .4rem;
        background: linear-gradient(90deg, #1f9d6b 0%, #e0b23a 55%, #d64545 100%);}
.marker {position: absolute; top: -6px; width: 4px; height: 26px; background: #f4f6fb; border-radius: 2px;}
.tick {position: absolute; top: -4px; width: 2px; height: 22px; background: #0b1220; opacity: .85;}
.scale {display: flex; justify-content: space-between; font-size: .75rem; color: #93a0bd;}
.decision {margin-top: 1rem; padding: .8rem 1rem; border-radius: 10px; font-weight: 600;}
.review {background: rgba(214,69,69,.15); border: 1px solid #d64545; color: #ffb3b3;}
.approve {background: rgba(31,157,107,.15); border: 1px solid #1f9d6b; color: #9fe3c6;}
.reason {padding: .35rem 0; border-bottom: 1px solid #222d45; color: #d6dcea; font-size: .93rem;}
.up {color: #ff8c8c; font-weight: 700;} .down {color: #7fd8b4; font-weight: 700;}
.muted {color: #93a0bd; font-size: .85rem;}
</style>
""", unsafe_allow_html=True)


@st.cache_resource
def load_assets():
    model = joblib.load(HERE / "model" / "fraud_model.pkl")
    meta = json.loads((HERE / "model" / "model_metadata.json").read_text())
    return model, meta, shap.TreeExplainer(model)


model, meta, explainer = load_assets()
FEATURES = meta["input_features"]
THRESHOLD = meta["decision_threshold"]
HIGH_VALUE = meta["high_value_threshold"]
M = meta["test_metrics"]

LABELS = {
    "DayNumber": "Day of month", "HourOfSimulation": "Hour of day",
    "IsFlaggedFraud": "Flagged by the old rule", "Amount": "Amount",
    "OldBalanceOrig": "Sender balance before", "OldBalanceDest": "Receiver balance before",
    "NewBalanceDest": "Receiver balance after", "DestinationBalanceChange": "Change in receiver balance",
    "HighValueTransaction": "High-value transaction (top 5%)",
    "PeriodOfDay_Evening": "Evening", "PeriodOfDay_Morning": "Morning", "PeriodOfDay_Night": "Night",
    "TransactionType_CASH_OUT": "Type is CASH_OUT", "TransactionType_DEBIT": "Type is DEBIT",
    "TransactionType_PAYMENT": "Type is PAYMENT", "TransactionType_TRANSFER": "Type is TRANSFER",
}

def describe(k: str, x: float) -> str:
    """Reason text that states what is true about this payment, not just the feature name."""
    if k.startswith("TransactionType_"):
        t = k.split("_", 1)[1]
        return f"Type is {t}" if x else f"Type is not {t}"
    if k.startswith("PeriodOfDay_"):
        p = k.split("_", 1)[1].lower()
        return f"Happened at {p}" if x else f"Not at {p}"
    if k == "IsFlaggedFraud":
        return "Flagged by the old rule" if x else "Not flagged by the old rule"
    if k == "HighValueTransaction":
        return "High-value amount (top 5%)" if x else "Not a high-value amount"
    return f"{LABELS[k]}: {x:,.0f}"


EXAMPLES = {
    "Everyday payment (low risk)": dict(ttype="PAYMENT", amount=1_850.0, old_orig=24_000.0,
                                        old_dest=0.0, new_dest=0.0, day=6, hour=11, flagged=False),
    "Transfer that empties the account (high risk)": dict(ttype="TRANSFER", amount=181_000.0,
                                                          old_orig=181_000.0, old_dest=0.0, new_dest=0.0,
                                                          day=20, hour=3, flagged=False),
    "Large cash-out (medium risk)": dict(ttype="CASH_OUT", amount=181_000.0, old_orig=181_000.0,
                                         old_dest=21_182.0, new_dest=0.0, day=20, hour=3, flagged=False),
}
DEFAULT = dict(ttype="TRANSFER", amount=50_000.0, old_orig=60_000.0, old_dest=0.0, new_dest=0.0,
               day=15, hour=14, flagged=False)


def period_of_day(hour: int) -> str:
    # Same bands as Dim_Time in 04_Star_Schema.sql
    if 1 <= hour <= 6:
        return "Night"
    if 7 <= hour <= 12:
        return "Morning"
    if 13 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def build_row(v: dict) -> pd.DataFrame:
    p = period_of_day(v["hour"])
    row = {
        "DayNumber": v["day"], "HourOfSimulation": v["hour"], "IsFlaggedFraud": int(v["flagged"]),
        "Amount": v["amount"], "OldBalanceOrig": v["old_orig"], "OldBalanceDest": v["old_dest"],
        "NewBalanceDest": v["new_dest"], "DestinationBalanceChange": v["new_dest"] - v["old_dest"],
        "HighValueTransaction": int(v["amount"] >= HIGH_VALUE),
        "PeriodOfDay_Evening": int(p == "Evening"), "PeriodOfDay_Morning": int(p == "Morning"),
        "PeriodOfDay_Night": int(p == "Night"),
        "TransactionType_CASH_OUT": int(v["ttype"] == "CASH_OUT"),
        "TransactionType_DEBIT": int(v["ttype"] == "DEBIT"),
        "TransactionType_PAYMENT": int(v["ttype"] == "PAYMENT"),
        "TransactionType_TRANSFER": int(v["ttype"] == "TRANSFER"),
    }
    return pd.DataFrame([row])[FEATURES]


def contribution_chart(contrib: pd.Series, xrow: pd.Series):
    top = contrib.head(8)[::-1]
    fig, ax = plt.subplots(figsize=(6.2, 3.6))
    fig.patch.set_facecolor("#161f33")
    ax.set_facecolor("#161f33")
    colors = ["#ff6b6b" if v > 0 else "#4fd1a1" for v in top.values]
    ax.barh([describe(k, xrow[k]) for k in top.index], top.values, color=colors, height=0.6)
    ax.axvline(0, color="#56627d", lw=1)
    ax.tick_params(colors="#c8d0e2", labelsize=9)
    for s in ax.spines.values():
        s.set_visible(False)
    ax.set_xlabel("Push toward fraud (red) or toward legitimate (green)", color="#93a0bd", fontsize=8.5)
    fig.tight_layout()
    return fig


# ------------------------------------------------------------------ header
st.markdown(f"""
<div class="hero">
  <h1>🛡️ EFPIP Fraud Risk Scorer</h1>
  <p>Score a single payment for fraud risk, get a decision, and see exactly why, using the corrected
  16-feature model from the <a href="{REPO}" style="color:#9cc3ff">Enterprise FinTech Payment Intelligence Platform</a>.</p>
  <span class="chip">Random Forest</span><span class="chip">SHAP explanations</span>
  <span class="chip">PaySim, 6.36M transactions</span><span class="chip">Leakage-checked features</span>
</div>
""", unsafe_allow_html=True)

k1, k2, k3, k4 = st.columns(4)
for col, val, lab in [(k1, f"{M['Recall']:.0%}", "Fraud caught (recall)"),
                      (k2, f"{M['Precision']:.0%}", "Flags that are fraud (precision)"),
                      (k3, f"{M['ROC_AUC']:.3f}", "ROC AUC"),
                      (k4, f"{THRESHOLD:.2f}", "Decision threshold")]:
    col.markdown(f'<div class="kpi"><div class="v">{val}</div><div class="l">{lab}</div></div>',
                 unsafe_allow_html=True)
st.write("")

tab_score, tab_model = st.tabs(["Score a transaction", "About the model"])

# ------------------------------------------------------------------ scoring tab
with tab_score:
    left, right = st.columns([1, 1.15], gap="large")

    with left:
        st.markdown("#### Transaction details")
        choice = st.selectbox("Start from an example", ["Custom"] + list(EXAMPLES))
        d = EXAMPLES.get(choice, DEFAULT)
        with st.form("txn"):
            types = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]
            ttype = st.selectbox("Transaction type", types, index=types.index(d["ttype"]))
            a, b = st.columns(2)
            amount = a.number_input("Amount", min_value=0.0, value=d["amount"], step=1000.0)
            old_orig = b.number_input("Sender balance before", min_value=0.0, value=d["old_orig"], step=1000.0)
            old_dest = a.number_input("Receiver balance before", min_value=0.0, value=d["old_dest"], step=1000.0)
            new_dest = b.number_input("Receiver balance after", min_value=0.0, value=d["new_dest"], step=1000.0)
            day = a.slider("Day of month", 1, 31, d["day"])
            hour = b.slider("Hour of day", 1, 24, d["hour"])
            flagged = st.checkbox("Flagged by the old rule", value=d["flagged"])
            submitted = st.form_submit_button("Score this transaction", type="primary",
                                              use_container_width=True)

    with right:
        st.markdown("#### Risk assessment")
        if not submitted:
            st.markdown('<div class="card"><p class="muted">Pick an example or enter a transaction, '
                        'then press <b>Score this transaction</b>. The risk score, the decision and the '
                        'reasons behind it appear here.</p></div>', unsafe_allow_html=True)
        else:
            X = build_row(dict(ttype=ttype, amount=amount, old_orig=old_orig, old_dest=old_dest,
                               new_dest=new_dest, day=day, hour=hour, flagged=flagged))
            prob = float(model.predict_proba(X)[0, 1])
            review = prob >= THRESHOLD
            decision = ('<div class="decision review">🚩 Send for review: the score is above the '
                        f'{THRESHOLD:.2f} threshold</div>') if review else \
                       ('<div class="decision approve">✅ Approve: the score is below the '
                        f'{THRESHOLD:.2f} threshold</div>')
            st.markdown(f"""
            <div class="card">
              <div class="muted">Fraud risk score</div>
              <div class="score">{prob:.1%}</div>
              <div class="gauge">
                <div class="tick" style="left:{THRESHOLD*100:.1f}%"></div>
                <div class="marker" style="left:calc({prob*100:.1f}% - 2px)"></div>
              </div>
              <div class="scale"><span>0%</span><span>threshold {THRESHOLD:.0%}</span><span>100%</span></div>
              {decision}
            </div>""", unsafe_allow_html=True)

            sv = explainer(X)
            vals = sv.values[0, :, 1] if sv.values.ndim == 3 else sv.values[0]
            base = sv.base_values[0, 1] if np.ndim(sv.base_values) == 2 else sv.base_values[0]
            contrib = pd.Series(vals, index=FEATURES).sort_values(key=np.abs, ascending=False)

            st.markdown("#### Why this score")
            reasons = "".join(
                f'<div class="reason"><span class="{"up" if v > 0 else "down"}">'
                f'{"▲ raised" if v > 0 else "▼ lowered"}</span> &nbsp;{describe(k, X.iloc[0][k])}</div>'
                for k, v in contrib.head(5).items())
            st.markdown(reasons, unsafe_allow_html=True)
            st.pyplot(contribution_chart(contrib, X.iloc[0]), clear_figure=True)

            with st.expander("Full SHAP waterfall"):
                exp = shap.Explanation(values=vals, base_values=base, data=X.iloc[0].values,
                                       feature_names=[LABELS[f] for f in FEATURES])
                fig = plt.figure()
                shap.plots.waterfall(exp, max_display=10, show=False)
                st.pyplot(fig, clear_figure=True)

# ------------------------------------------------------------------ model tab
with tab_model:
    c1, c2 = st.columns([1.1, 1], gap="large")
    with c1:
        st.markdown("#### How the model was built")
        st.markdown(f"""
1. **Data:** PaySim, 6.36M simulated mobile-money transactions, 8,213 of them fraud. The existing rule caught only 16.
2. **Leakage check:** 4 features encoded a simulator artifact (sender balances zeroed in fraud cases). Removing them dropped results from 95.7% precision / 99.5% recall to an honest 78.5% / 85.0% (notebook 06B).
3. **This app's model:** a compact Random Forest on the same 16 features and the same train/test split, trained on raw values so it can take real amounts.
4. **Threshold:** set to catch at least 85% of fraud on a validation slice. On the test set it caught **{M['Recall']:.1%}** of fraud with **{M['Precision']:.1%}** precision.
5. **Explanations:** SHAP shows how much each factor pushed a score up or down.
""")
        st.markdown(f"[Full project on GitHub]({REPO})")
    with c2:
        st.markdown("#### What drives fraud predictions")
        if GLOBAL_SHAP.exists():
            st.image(str(GLOBAL_SHAP), use_container_width=True)
        else:
            st.markdown('<p class="muted">Top drivers (mean SHAP): sender balance before, transaction '
                        'type TRANSFER, amount, change in receiver balance, transaction type CASH_OUT.</p>',
                        unsafe_allow_html=True)

st.divider()
st.caption(
    "Built on PaySim, a public dataset of simulated mobile-money payments, so scores show how the model "
    "behaves, not real-world fraud risk. Headline project results for the corrected model: 78.47% precision, "
    "84.97% recall (notebook 06B). The KPIs above are this compact app model's own test-set results."
)

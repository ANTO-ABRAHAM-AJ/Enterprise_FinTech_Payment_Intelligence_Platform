"""EFPIP Payment Risk Console: a Streamlit prototype of the corrected 16-feature fraud model."""
import hashlib
import io
import json
from datetime import datetime
from pathlib import Path

import joblib
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
import shap
import streamlit as st

HERE = Path(__file__).parent
REPO = "https://github.com/ANTO-ABRAHAM-AJ/Enterprise_FinTech_Payment_Intelligence_Platform"
CASE_STUDY = "https://anto-abraham.vercel.app/efpip"
GLOBAL_SHAP = HERE.parent / "04_Machine_Learning" / "images" / "shap_corrected_01_global_feature_importance.png"

# Test-set counts for this app model (notebook 06C results)
TEST_FRAUDS, CAUGHT, FALSE_ALARMS = 1_643, 1_363, 344
BATCH_LIMIT = 5_000

st.set_page_config(page_title="EFPIP · Payment Risk Console", page_icon=":material/shield:", layout="wide")

# ------------------------------------------------------------------ style
st.markdown("""
<style>
html, body, [class*="css"] {font-family: -apple-system, BlinkMacSystemFont, "Segoe UI", Inter, Roboto, sans-serif;}
.block-container {padding-top: 3.4rem; max-width: 1180px;}
h4 {font-weight: 600 !important; letter-spacing: -.01em;}
.topbar {display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: .8rem;
         padding: 1rem 1.2rem; border: 1px solid #1f2a44; border-radius: 12px; background: #0f1729; margin-bottom: 1rem;}
.brand {display: flex; align-items: center; gap: .8rem;}
.logo {width: 38px; height: 38px; border-radius: 9px; background: #4f8cff; color: #0b1220; font-weight: 800;
       display: flex; align-items: center; justify-content: center; font-size: 1.05rem;}
.brand .t {font-size: 1.15rem; font-weight: 700; color: #f1f4fa; line-height: 1.2;}
.brand .s {font-size: .8rem; color: #8b97b3;}
.pills {display: flex; gap: .4rem; flex-wrap: wrap;}
.pill {font-size: .74rem; padding: .22rem .6rem; border-radius: 6px; border: 1px solid #2a3858; color: #b9c4dc; background: #131d33;}
.pill.amber {border-color: #6b5520; color: #e8c46a; background: #1e1a10;}
.tiles {display: grid; grid-template-columns: repeat(5, 1fr); gap: .6rem; margin-bottom: 1rem;}
.tiles.t4 {grid-template-columns: repeat(4, 1fr);}
@media (max-width: 900px) {.tiles, .tiles.t4 {grid-template-columns: repeat(2, 1fr);}}
.tile {border: 1px solid #1f2a44; border-radius: 10px; padding: .75rem .9rem; background: #0f1729;}
.tile .l {font-size: .7rem; color: #8b97b3; text-transform: uppercase; letter-spacing: .06em;}
.tile .v {font-size: 1.35rem; font-weight: 700; color: #f1f4fa; margin-top: .15rem;}
.tile .n {font-size: .74rem; color: #8b97b3;}
.sec {font-size: .7rem; color: #8b97b3; text-transform: uppercase; letter-spacing: .08em; margin: .6rem 0 .1rem;}
.panel {border: 1px solid #1f2a44; border-radius: 12px; background: #0f1729; padding: 1.1rem 1.2rem;}
.case {display: flex; justify-content: space-between; font-size: .78rem; color: #8b97b3; margin-bottom: .6rem;}
.case b {color: #c9d3ea; font-weight: 600;}
.scorerow {display: flex; align-items: flex-end; justify-content: space-between; gap: 1rem; flex-wrap: wrap;}
.score {font-size: 2.9rem; font-weight: 750; color: #f1f4fa; line-height: 1;}
.score small {font-size: .9rem; color: #8b97b3; font-weight: 500; margin-left: .3rem;}
.band {font-size: .75rem; font-weight: 700; padding: .3rem .65rem; border-radius: 6px; letter-spacing: .04em;}
.band.low {background: #0f2a21; color: #5fd3a2; border: 1px solid #1d5a43;}
.band.med {background: #2a2310; color: #e8c46a; border: 1px solid #5f4c1c;}
.band.high {background: #2c1418; color: #ff8a8a; border: 1px solid #6b2a31;}
.track {position: relative; height: 8px; border-radius: 99px; background: #1a2540; margin: 1rem 0 .35rem;}
.fill {position: absolute; left: 0; top: 0; bottom: 0; border-radius: 99px;}
.thr {position: absolute; top: -5px; width: 2px; height: 18px; background: #c9d3ea;}
.scale {display: flex; justify-content: space-between; font-size: .7rem; color: #6f7c99;}
.decision {display: flex; justify-content: space-between; align-items: center; flex-wrap: wrap; gap: .6rem;
           margin-top: 1rem; padding: .75rem .9rem; border-radius: 9px; border: 1px solid #1f2a44; background: #0b1220;}
.decision .k {font-size: .7rem; color: #8b97b3; text-transform: uppercase; letter-spacing: .06em;}
.decision .d {font-weight: 750; font-size: 1rem; letter-spacing: .03em;}
.decision .d.hold {color: #ff8a8a;} .decision .d.ok {color: #5fd3a2;}
.decision .a {font-size: .82rem; color: #b9c4dc; flex-basis: 100%;}
.drivers {margin-top: .4rem;}
.drv {display: grid; grid-template-columns: minmax(0, 1.5fr) minmax(0, 1fr) 4.2rem; align-items: center; gap: .7rem;
      padding: .45rem 0; border-bottom: 1px solid #1a2540; font-size: .86rem; color: #dfe5f2;}
.drv.hd {font-size: .68rem; color: #8b97b3; text-transform: uppercase; letter-spacing: .06em; border-bottom: 1px solid #26324f;}
.drv.dim {opacity: .42;}
.drv .imp {text-align: right; font-variant-numeric: tabular-nums; font-weight: 600;}
.drv .imp.up {color: #ff8a8a;} .drv .imp.dn {color: #5fd3a2;}
.eff {position: relative; height: 8px;}
.eff .mid {position: absolute; left: 50%; top: -3px; bottom: -3px; width: 1px; background: #3a4766;}
.eff .bar {position: absolute; top: 0; bottom: 0; border-radius: 3px;}
.note {font-size: .76rem; color: #7d89a6; margin-top: .5rem;}
.empty {border: 1px dashed #26324f; border-radius: 12px; padding: 2rem 1.2rem; text-align: center; color: #8b97b3; font-size: .9rem;}
.empty b {color: #c9d3ea;}
.kv {font-size: .88rem; color: #c9d3ea; line-height: 1.6;}
.kv b {color: #f1f4fa;}
table.mc {width: 100%; border-collapse: collapse; font-size: .85rem; color: #dfe5f2;}
table.mc th {text-align: left; color: #8b97b3; font-weight: 600; font-size: .72rem; text-transform: uppercase;
             letter-spacing: .05em; border-bottom: 1px solid #26324f; padding: .45rem .4rem;}
table.mc td {border-bottom: 1px solid #1a2540; padding: .45rem .4rem;}
.foot {font-size: .75rem; color: #6f7c99; margin-top: 1.4rem; border-top: 1px solid #1a2540; padding-top: .8rem;}
</style>
""", unsafe_allow_html=True)


# ------------------------------------------------------------------ model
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
H = meta.get("headline_metrics_06B", {"Precision": 0.7847, "Recall": 0.8497})
TYPES = ["CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER"]

LABELS = {
    "DayNumber": "Day of month", "HourOfSimulation": "Hour of day",
    "IsFlaggedFraud": "Flagged by the old rule", "Amount": "Amount",
    "OldBalanceOrig": "Sender balance before", "OldBalanceDest": "Receiver balance before",
    "NewBalanceDest": "Receiver balance after", "DestinationBalanceChange": "Change in receiver balance",
    "HighValueTransaction": "High-value amount (top 5%)",
    "PeriodOfDay_Evening": "Evening", "PeriodOfDay_Morning": "Morning", "PeriodOfDay_Night": "Night",
    "TransactionType_CASH_OUT": "Type is CASH_OUT", "TransactionType_DEBIT": "Type is DEBIT",
    "TransactionType_PAYMENT": "Type is PAYMENT", "TransactionType_TRANSFER": "Type is TRANSFER",
}


def describe(k: str, x: float) -> str:
    """State what is true about this payment, not just the feature name."""
    if k.startswith("TransactionType_"):
        t = k.split("_", 1)[1]
        return f"Type is {t}" if x else f"Type is not {t}"
    if k.startswith("PeriodOfDay_"):
        p = k.split("_", 1)[1].lower()
        return f"Made at {p}" if x else f"Not made at {p}"
    if k == "IsFlaggedFraud":
        return "Flagged by the old rule" if x else "Not flagged by the old rule"
    if k == "HighValueTransaction":
        return "High-value amount (top 5%)" if x else "Not a high-value amount"
    if k in ("DayNumber", "HourOfSimulation"):
        return f"{LABELS[k]}: {int(x)}"
    return f"{LABELS[k]}: {x:,.0f}"


def grouped_drivers(vals: np.ndarray, xrow: pd.Series, ttype: str, hour: int) -> pd.Series:
    """Combine SHAP values that describe one fact into a single row, so every driver is a true statement about
    the payment. SHAP values are additive, so each group's total is exact and the rows still sum to the score."""
    v = dict(zip(FEATURES, vals))
    pick = lambda keys: sum(v[k] for k in keys)
    out = {
        f"Type: {ttype}": pick([f for f in FEATURES if f.startswith("TransactionType_")]),
        f"Time of day: hour {int(hour)} ({period_of_day(int(hour)).lower()})":
            pick(["HourOfSimulation"] + [f for f in FEATURES if f.startswith("PeriodOfDay_")]),
        f"Amount: {xrow['Amount']:,.0f}" + (" (top 5%)" if xrow["HighValueTransaction"] else ""):
            pick(["Amount", "HighValueTransaction"]),
        f"Sender balance before: {xrow['OldBalanceOrig']:,.0f}": v["OldBalanceOrig"],
        f"Receiver balance before: {xrow['OldBalanceDest']:,.0f}": v["OldBalanceDest"],
        f"Receiver balance after: {xrow['NewBalanceDest']:,.0f}": v["NewBalanceDest"],
        f"Change in receiver balance: {xrow['DestinationBalanceChange']:,.0f}": v["DestinationBalanceChange"],
        f"Day of month: {int(xrow['DayNumber'])}": v["DayNumber"],
        "Flagged by the old rule: " + ("Yes" if xrow["IsFlaggedFraud"] else "No"): v["IsFlaggedFraud"],
    }
    return pd.Series(out).sort_values(key=np.abs, ascending=False)


def is_absent(k: str, x: float) -> bool:
    """'Is not' drivers (a yes/no feature that is off) are shown faded so the payment's real facts stand out."""
    return (k.startswith(("TransactionType_", "PeriodOfDay_")) or k in ("IsFlaggedFraud", "HighValueTransaction")) and not x


SCENARIOS = {
    "Everyday payment": dict(ttype="PAYMENT", amount=1_850.0, old_orig=24_000.0,
                             old_dest=0.0, new_dest=0.0, day=6, hour=11, flagged=False),
    "Transfer that empties the account": dict(ttype="TRANSFER", amount=181_000.0, old_orig=181_000.0,
                                              old_dest=0.0, new_dest=0.0, day=20, hour=3, flagged=False),
    "Large cash-out": dict(ttype="CASH_OUT", amount=181_000.0, old_orig=181_000.0,
                           old_dest=21_182.0, new_dest=0.0, day=20, hour=3, flagged=False),
}
DEFAULT = dict(ttype="TRANSFER", amount=50_000.0, old_orig=60_000.0, old_dest=0.0, new_dest=0.0,
               day=15, hour=14, flagged=False)

BATCH_COLS = ["type", "amount", "sender_balance_before", "receiver_balance_before",
              "receiver_balance_after", "day", "hour", "flagged_by_old_rule"]
SAMPLE_BATCH = pd.DataFrame([
    ["PAYMENT", 2500, 40000, 0, 0, 10, 19, 0],
    ["CASH_IN", 50000, 10000, 200000, 150000, 5, 11, 0],
    ["TRANSFER", 5000, 30000, 20000, 25000, 8, 20, 0],
    ["DEBIT", 3000, 20000, 50000, 53000, 3, 15, 0],
    ["TRANSFER", 5000, 5000, 0, 0, 8, 20, 0],
    ["TRANSFER", 900000, 900000, 0, 0, 25, 2, 0],
    ["TRANSFER", 900000, 900000, 100000, 1000000, 25, 2, 0],
    ["CASH_OUT", 300000, 300000, 0, 0, 12, 4, 0],
    ["CASH_OUT", 300000, 300000, 500000, 800000, 12, 4, 0],
    ["CASH_OUT", 300000, 300000, 500000, 800000, 12, 12, 0],
    ["TRANSFER", 181000, 362000, 0, 0, 20, 3, 0],
    ["PAYMENT", 12000, 90000, 0, 0, 14, 9, 0],
], columns=BATCH_COLS)


def period_of_day(hour: int) -> str:
    # Same bands as Dim_Time in 04_Star_Schema.sql
    if 1 <= hour <= 6:
        return "Night"
    if 7 <= hour <= 12:
        return "Morning"
    if 13 <= hour <= 18:
        return "Afternoon"
    return "Evening"


def build_frame(df: pd.DataFrame) -> pd.DataFrame:
    """df has columns ttype, amount, old_orig, old_dest, new_dest, day, hour, flagged."""
    p = df["hour"].astype(int).map(period_of_day)
    out = pd.DataFrame({
        "DayNumber": df["day"].astype(int), "HourOfSimulation": df["hour"].astype(int),
        "IsFlaggedFraud": df["flagged"].astype(int), "Amount": df["amount"].astype(float),
        "OldBalanceOrig": df["old_orig"].astype(float), "OldBalanceDest": df["old_dest"].astype(float),
        "NewBalanceDest": df["new_dest"].astype(float),
        "DestinationBalanceChange": df["new_dest"].astype(float) - df["old_dest"].astype(float),
        "HighValueTransaction": (df["amount"].astype(float) >= HIGH_VALUE).astype(int),
        "PeriodOfDay_Evening": (p == "Evening").astype(int), "PeriodOfDay_Morning": (p == "Morning").astype(int),
        "PeriodOfDay_Night": (p == "Night").astype(int),
        "TransactionType_CASH_OUT": (df["ttype"] == "CASH_OUT").astype(int),
        "TransactionType_DEBIT": (df["ttype"] == "DEBIT").astype(int),
        "TransactionType_PAYMENT": (df["ttype"] == "PAYMENT").astype(int),
        "TransactionType_TRANSFER": (df["ttype"] == "TRANSFER").astype(int),
    })
    return out[FEATURES]


def shap_values(X: pd.DataFrame):
    sv = explainer(X)
    vals = sv.values[:, :, 1] if sv.values.ndim == 3 else sv.values
    base = sv.base_values[0, 1] if np.ndim(sv.base_values) == 2 else sv.base_values[0]
    return vals, float(base)


def band(p: float):
    if p >= THRESHOLD:
        return "HIGH", "high"
    if p >= 0.30:
        return "MEDIUM", "med"
    return "LOW", "low"


def fmt(x: float) -> str:
    return f"{x:,.0f}"


# ------------------------------------------------------------------ header
st.markdown(f"""
<div class="topbar">
  <div class="brand"><div class="logo">E</div>
    <div><div class="t">Payment Risk Console</div>
    <div class="s">EFPIP · fraud scoring for a single payment or a batch</div></div></div>
  <div class="pills">
    <span class="pill">Model RF-16 · v{meta.get('version', '2.0.0')}</span>
    <span class="pill">Threshold {THRESHOLD:.2f}</span>
    <span class="pill">SHAP explanations</span>
    <span class="pill amber">Prototype · simulated PaySim data</span>
  </div>
</div>
<div class="tiles">
  <div class="tile"><div class="l">Fraud caught</div><div class="v">{M['Recall']:.2%}</div>
    <div class="n">{CAUGHT:,} of {TEST_FRAUDS:,} test frauds</div></div>
  <div class="tile"><div class="l">Precision</div><div class="v">{M['Precision']:.2%}</div>
    <div class="n">{FALSE_ALARMS:,} false alarms</div></div>
  <div class="tile"><div class="l">ROC AUC</div><div class="v">{M['ROC_AUC']:.3f}</div>
    <div class="n">ranking quality</div></div>
  <div class="tile"><div class="l">PR AUC</div><div class="v">{M['PR_AUC']:.3f}</div>
    <div class="n">for rare fraud</div></div>
  <div class="tile"><div class="l">Baseline rule</div><div class="v">16</div>
    <div class="n">of 8,213 frauds caught</div></div>
</div>
""", unsafe_allow_html=True)

if "log" not in st.session_state:
    st.session_state.log = []
if "last" not in st.session_state:
    st.session_state.last = None

tab_score, tab_batch, tab_log, tab_card = st.tabs(["Score a payment", "Batch scoring", "Decision log", "Model card"])

# ------------------------------------------------------------------ single payment
with tab_score:
    left, right = st.columns([1, 1.2], gap="large")

    with left:
        st.markdown("#### Payment details")
        choice = st.selectbox("Load a scenario", ["Custom payment"] + list(SCENARIOS))
        d = SCENARIOS.get(choice, DEFAULT)
        with st.form("txn", border=True):
            st.markdown('<div class="sec">Payment</div>', unsafe_allow_html=True)
            a, b = st.columns(2)
            ttype = a.selectbox("Type", TYPES, index=TYPES.index(d["ttype"]))
            amount = b.number_input("Amount", min_value=0.0, value=d["amount"], step=1000.0, format="%.0f")
            st.markdown('<div class="sec">Sender account</div>', unsafe_allow_html=True)
            old_orig = st.number_input("Balance before payment", min_value=0.0, value=d["old_orig"],
                                       step=1000.0, format="%.0f")
            st.markdown('<div class="sec">Receiver account</div>', unsafe_allow_html=True)
            a, b = st.columns(2)
            old_dest = a.number_input("Balance before", min_value=0.0, value=d["old_dest"], step=1000.0, format="%.0f")
            new_dest = b.number_input("Balance after", min_value=0.0, value=d["new_dest"], step=1000.0, format="%.0f")
            st.markdown('<div class="sec">Timing and legacy rule</div>', unsafe_allow_html=True)
            a, b = st.columns(2)
            day = a.slider("Day of month", 1, 31, d["day"])
            hour = b.slider("Hour of day", 1, 24, d["hour"])
            flagged = st.checkbox("Flagged by the old rule", value=d["flagged"])
            submitted = st.form_submit_button("Run risk check", type="primary", width="stretch")

    if submitted:
        raw = dict(ttype=ttype, amount=amount, old_orig=old_orig, old_dest=old_dest,
                   new_dest=new_dest, day=day, hour=hour, flagged=flagged)
        X = build_frame(pd.DataFrame([raw]))
        prob = float(model.predict_proba(X)[0, 1])
        vals, base = shap_values(X)
        case = "EF-" + hashlib.sha1(json.dumps(raw, sort_keys=True).encode()).hexdigest()[:6].upper()
        st.session_state.last = dict(raw=raw, X=X, prob=prob, vals=vals[0], base=base, case=case,
                                     at=datetime.now().strftime("%H:%M:%S"))
        lbl, _ = band(prob)
        st.session_state.log.insert(0, {
            "Case": case, "Time": st.session_state.last["at"], "Type": ttype, "Amount": amount,
            "Risk score": round(prob * 100, 1), "Band": lbl,
            "Decision": "Hold for review" if prob >= THRESHOLD else "Approve"})

    with right:
        st.markdown("#### Risk decision")
        r = st.session_state.last
        if r is None:
            st.markdown('<div class="empty"><b>No payment scored yet.</b><br>Load a scenario or enter a payment, '
                        'then press <b>Run risk check</b>. The score, decision and risk drivers appear here.</div>',
                        unsafe_allow_html=True)
        else:
            prob, xrow = r["prob"], r["X"].iloc[0]
            lbl, cls = band(prob)
            hold = prob >= THRESHOLD
            color = "#ff8a8a" if hold else ("#e8c46a" if cls == "med" else "#5fd3a2")
            action = ("Hold the payment and route it to the fraud analyst queue before release."
                      if hold else "Release the payment. No manual review needed at this threshold.")
            st.markdown(f"""
            <div class="panel">
              <div class="case"><span>Case <b>{r['case']}</b> · {r['raw']['ttype']} · {fmt(r['raw']['amount'])}</span>
                <span>Scored {r['at']}</span></div>
              <div class="scorerow">
                <div class="score">{prob*100:.1f}<small>/ 100 risk score</small></div>
                <span class="band {cls}">{lbl} RISK</span>
              </div>
              <div class="track"><div class="fill" style="width:{prob*100:.1f}%;background:{color}"></div>
                <div class="thr" style="left:{THRESHOLD*100:.1f}%"></div></div>
              <div class="scale"><span>0</span><span>review threshold {THRESHOLD*100:.0f}</span><span>100</span></div>
              <div class="decision">
                <span><span class="k">Decision</span><br>
                <span class="d {'hold' if hold else 'ok'}">{'HOLD FOR REVIEW' if hold else 'APPROVE'}</span></span>
                <span class="a">{action}</span>
              </div>
            </div>""", unsafe_allow_html=True)

            contrib = grouped_drivers(r["vals"], xrow, r["raw"]["ttype"], r["raw"]["hour"])
            mx = max(contrib.abs().max(), 1e-9)
            rows = ['<div class="drv hd"><span>Risk driver</span><span>Effect</span><span style="text-align:right">Impact</span></div>']
            for k, v in contrib.items():
                w = abs(v) / mx * 50
                bar = (f'<div class="bar" style="left:50%;width:{w:.1f}%;background:#ff6b6b"></div>' if v > 0 else
                       f'<div class="bar" style="left:{50 - w:.1f}%;width:{w:.1f}%;background:#3fc28f"></div>')
                rows.append(
                    f'<div class="drv"><span>{k}</span>'
                    f'<div class="eff"><div class="mid"></div>{bar}</div>'
                    f'<span class="imp {"up" if v > 0 else "dn"}">{v*100:+.1f}</span></div>')
            st.markdown("#### Risk drivers")
            st.markdown('<div class="drivers">' + "".join(rows) + "</div>"
                        f'<div class="note">Impact = SHAP contribution in percentage points. Every payment starts at '
                        f'{r["base"]*100:.0f} and the drivers move it to {prob*100:.1f}. Red raises risk, green lowers it.</div>', unsafe_allow_html=True)

            with st.expander("Technical view: SHAP waterfall"):
                exp = shap.Explanation(values=r["vals"], base_values=r["base"], data=xrow.values,
                                       feature_names=[LABELS[f] for f in FEATURES])
                fig = plt.figure()
                shap.plots.waterfall(exp, max_display=10, show=False)
                st.pyplot(fig, clear_figure=True)

# ------------------------------------------------------------------ batch
with tab_batch:
    st.markdown("#### Score a batch of payments")
    st.markdown(f'<div class="kv">Upload a CSV with one payment per row (up to {BATCH_LIMIT:,} rows), or run the sample '
                'batch. Each payment gets a risk score, a decision and its main risk driver.</div>',
                unsafe_allow_html=True)
    c1, c2 = st.columns([1, 1])
    c1.download_button("Download CSV template", SAMPLE_BATCH.head(0).to_csv(index=False),
                       file_name="payments_template.csv", mime="text/csv", width="stretch")
    use_sample = c2.button("Run sample batch (12 payments)", width="stretch")
    up = st.file_uploader("Upload payments CSV", type=["csv"])
    st.caption("Columns: " + ", ".join(BATCH_COLS) + ". Type is one of " + ", ".join(TYPES)
               + "; hour 1–24; day 1–31; flagged_by_old_rule 0 or 1.")

    batch, err = None, None
    if up is not None:
        try:
            batch = pd.read_csv(up)
        except Exception:
            err = "The file could not be read as a CSV."
    elif use_sample:
        batch = SAMPLE_BATCH.copy()

    if batch is not None and err is None:
        batch.columns = [c.strip().lower() for c in batch.columns]
        missing = [c for c in BATCH_COLS if c not in batch.columns]
        if missing:
            err = "Missing columns: " + ", ".join(missing)
        else:
            batch = batch[BATCH_COLS].head(BATCH_LIMIT).copy()
            batch["type"] = batch["type"].astype(str).str.strip().str.upper()
            nums = BATCH_COLS[1:]
            batch[nums] = batch[nums].apply(pd.to_numeric, errors="coerce")
            bad = (~batch["type"].isin(TYPES)) | batch[nums].isna().any(axis=1) | \
                  (~batch["hour"].between(1, 24)) | (~batch["day"].between(1, 31)) | (batch[nums[:-3]] < 0).any(axis=1)
            if bad.any():
                st.warning(f"{int(bad.sum())} row(s) skipped: unknown type, missing values or out-of-range day/hour.")
            batch = batch[~bad].reset_index(drop=True)
            if batch.empty:
                err = "No valid rows to score."

    if err:
        st.error(err)
    elif batch is not None:
        src = pd.DataFrame({"ttype": batch["type"], "amount": batch["amount"], "old_orig": batch["sender_balance_before"],
                            "old_dest": batch["receiver_balance_before"], "new_dest": batch["receiver_balance_after"],
                            "day": batch["day"], "hour": batch["hour"], "flagged": batch["flagged_by_old_rule"]})
        X = build_frame(src)
        probs = model.predict_proba(X)[:, 1]
        vals, _ = shap_values(X)
        top = []
        for n in range(len(X)):
            g = grouped_drivers(vals[n], X.iloc[n], src["ttype"].iloc[n], src["hour"].iloc[n])
            top.append(f"{g.index[0]} ({'raised' if g.iloc[0] > 0 else 'lowered'})")
        res = batch.copy()
        res["risk_score"] = (probs * 100).round(1)
        res["band"] = [band(p)[0] for p in probs]
        res["decision"] = np.where(probs >= THRESHOLD, "Hold for review", "Approve")
        res["main_driver"] = top
        res = res.sort_values("risk_score", ascending=False).reset_index(drop=True)
        held = res["decision"].eq("Hold for review")
        st.markdown(f"""
        <div class="tiles t4">
          <div class="tile"><div class="l">Payments scored</div><div class="v">{len(res):,}</div></div>
          <div class="tile"><div class="l">Held for review</div><div class="v">{int(held.sum()):,}</div>
            <div class="n">{held.mean():.0%} of the batch</div></div>
          <div class="tile"><div class="l">Value held</div><div class="v">{fmt(res.loc[held, 'amount'].sum())}</div></div>
          <div class="tile"><div class="l">Value released</div><div class="v">{fmt(res.loc[~held, 'amount'].sum())}</div></div>
        </div>""", unsafe_allow_html=True)
        st.dataframe(res, width="stretch", hide_index=True,
                     column_config={"risk_score": st.column_config.ProgressColumn("risk_score", min_value=0,
                                                                                    max_value=100, format="%.1f")})
        st.download_button("Download scored batch", res.to_csv(index=False), file_name="scored_payments.csv",
                           mime="text/csv")

# ------------------------------------------------------------------ log
with tab_log:
    st.markdown("#### Decision log")
    if not st.session_state.log:
        st.markdown('<div class="empty"><b>No decisions yet.</b><br>Every payment you score in this session is '
                    'logged here with its case ID, score and decision.</div>', unsafe_allow_html=True)
    else:
        log = pd.DataFrame(st.session_state.log)
        st.dataframe(log, width="stretch", hide_index=True)
        c1, c2 = st.columns([1, 1])
        c1.download_button("Download log", log.to_csv(index=False), file_name="decision_log.csv", mime="text/csv",
                           width="stretch")
        if c2.button("Clear log", width="stretch"):
            st.session_state.log = []
            st.rerun()
        st.caption("The log lives only in this browser session and is cleared when the page is closed.")

# ------------------------------------------------------------------ model card
with tab_card:
    c1, c2 = st.columns([1.1, 1], gap="large")
    with c1:
        st.markdown("#### Model card")
        st.markdown(f"""
<div class="kv">
<b>Purpose.</b> Score a payment's fraud risk and decide whether to release it or hold it for an analyst.
Built as a prototype for the EFPIP project; not a production system.<br><br>
<b>Data.</b> PaySim: 6,362,620 simulated mobile-money payments, 8,213 of them fraud (0.13%).
Fraud appears only in TRANSFER and CASH_OUT. The existing rule caught 16 of 8,213.<br><br>
<b>Model.</b> Random Forest, {meta['model_config']['n_estimators']} trees, max depth {meta['model_config']['max_depth']},
class weights instead of oversampling. Same train/test split as the project's notebooks (06C).<br><br>
<b>Features.</b> 16 inputs: payment type, amount, sender and receiver balances, timing, legacy flag.
Four balance features were removed after a leakage check because they carried a PaySim simulator artifact.<br><br>
<b>Decision threshold.</b> {THRESHOLD:.2f}, chosen on a validation slice to catch at least 85% of fraud.
</div>""", unsafe_allow_html=True)
        st.markdown("#### Performance on held-out test data")
        st.markdown(f"""
<table class="mc">
<tr><th>Model</th><th>Precision</th><th>Recall</th><th>Note</th></tr>
<tr><td>Original, 20 features</td><td>95.72%</td><td>99.45%</td><td>Inflated by leakage</td></tr>
<tr><td>Corrected, 16 features (06B)</td><td>{H['Precision']:.2%}</td><td>{H['Recall']:.2%}</td><td>Project headline</td></tr>
<tr><td>This app's model (06C)</td><td>{M['Precision']:.2%}</td><td>{M['Recall']:.2%}</td><td>Compact retrain for deployment</td></tr>
</table>""", unsafe_allow_html=True)
        st.markdown("#### Threshold trade-off")
        st.markdown("""
<table class="mc">
<tr><th>Threshold</th><th>Frauds caught</th><th>False alarms</th></tr>
<tr><td>0.88 (best F1)</td><td>1,293 of 1,643</td><td>61</td></tr>
<tr><td>0.81 (chosen)</td><td>1,363 of 1,643</td><td>344</td></tr>
</table>
<div class="note">Lowering the threshold catches 70 more frauds for 283 more good payments held. The right point is a
business decision on fraud loss, customer friction and analyst capacity.</div>""", unsafe_allow_html=True)
    with c2:
        st.markdown("#### What drives the model overall")
        if GLOBAL_SHAP.exists():
            st.image(str(GLOBAL_SHAP), width="stretch")
        else:
            st.markdown('<div class="kv">Top drivers (mean SHAP): sender balance before, type TRANSFER, amount, '
                        'change in receiver balance, type CASH_OUT.</div>', unsafe_allow_html=True)
        st.markdown("#### Limitations")
        st.markdown("""
<div class="kv">
· Trained and tested on simulated data; it has not been validated on real payments.<br>
· PaySim balances behave unlike real systems (for example, receiver balances that do not change), and the model partly learns that behavior.<br>
· Day of month reflects one simulated month and would be replaced by real calendar features in production.<br>
· SHAP shows how much each input moved this model's score, not what causes fraud.<br>
· Production would add an API, streaming, monitoring for drift, and regular retraining.
</div>""", unsafe_allow_html=True)
        st.markdown(f"[Project code on GitHub]({REPO}) · [Case study]({CASE_STUDY})")

st.markdown('<div class="foot">EFPIP Payment Risk Console · built by Anto Abraham A J · prototype on PaySim simulated data; '
            'scores show how the model behaves, not real-world fraud risk.</div>', unsafe_allow_html=True)

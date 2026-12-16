import streamlit as st
import pandas as pd

# ============================================================
# WIND POWER FORECASTING | Research Results Dashboard
# Single-file Streamlit app. Replace NOTEBOOK_URL after
# uploading your Colab .ipynb file to GitHub.
# ============================================================

st.set_page_config(
    page_title="Wind Power Forecasting | Research Dashboard",
    page_icon="🌬️",
    layout="wide",
    initial_sidebar_state="expanded",
)

NOTEBOOK_URL = ""  # Paste your public GitHub notebook URL here later.

# Results: means across 3 random seeds, Penmanshiel SCADA 2017.
RESULTS = [
    ["10 min", "Persistence", 121.980003, 187.240005, 0.964, 0.927],
    ["10 min", "LSTM", 123.595001, 182.501007, 0.965, 0.931],
    ["10 min", "STGCN static graph", 134.785004, 195.276001, 0.960, 0.921],
    ["10 min", "Dynamic graph", 132.705994, 192.490005, 0.961, 0.923],
    ["10 min", "Dynamic graph + multi-scale", 132.375000, 192.057999, 0.961, 0.924],
    ["10 min", "Wake graph + multi-scale", 136.050995, 195.955994, 0.960, 0.920],
    ["1 hour", "Persistence", 243.957001, 363.182007, 0.864, 0.727],
    ["1 hour", "LSTM", 246.604996, 341.093994, 0.872, 0.759],
    ["1 hour", "STGCN static graph", 253.395004, 347.330994, 0.867, 0.750],
    ["1 hour", "Dynamic graph", 252.080002, 346.597992, 0.867, 0.751],
    ["1 hour", "Dynamic graph + multi-scale", 253.358002, 346.477997, 0.867, 0.751],
    ["1 hour", "Wake graph + multi-scale", 254.054001, 347.890991, 0.866, 0.749],
]
df = pd.DataFrame(
    RESULTS,
    columns=["Forecast horizon", "Model", "MAE (kW)", "RMSE (kW)", "R", "R²"],
)

# Theme / styling
st.markdown("""
<style>
    .stApp { background: #0b1220; color: #e8eef8; }
    [data-testid="stSidebar"] { background: #101a2b; }
    .hero {
        padding: 28px 30px; border-radius: 18px;
        background: linear-gradient(120deg, #142b46, #183e52 55%, #1b3449);
        border: 1px solid #294c66; margin-bottom: 18px;
    }
    .hero h1 { color: #f5f9ff; margin: 0; font-size: 2.15rem; }
    .hero p { color: #c1d2e5; margin: 8px 0 0 0; font-size: 1rem; }
    .eyebrow { color: #65d6c4; font-weight: 700; letter-spacing: .13em; font-size: .75rem; }
    div[data-testid="stMetric"] {
        background: #111f32; border: 1px solid #243b55;
        padding: 16px 18px; border-radius: 14px;
    }
    div[data-testid="stMetricLabel"] { color: #a9bfd5; }
    div[data-testid="stMetricValue"] { color: #f4f8ff; }
    .section-note { color: #a9bfd5; font-size: .92rem; }
    .small-muted { color: #9eb2c8; font-size: .82rem; }
    .pill {
        display:inline-block; padding:5px 10px; border-radius:20px;
        background:#173b46; color:#80e4d1; font-size:.78rem; margin-right:6px;
    }
    h2, h3 { color: #eff6ff; }
    [data-testid="stDataFrame"] { border: 1px solid #263d57; border-radius: 12px; }
    a { color: #76d9ce !important; }
</style>
""", unsafe_allow_html=True)

with st.sidebar:
    st.markdown("## 🌬️ Wind Research")
    st.caption("SCADA-based forecasting study")
    page = st.radio(
        "NAVIGATION",
        ["Overview", "Model Comparison", "Research Methodology", "About & Notebook"],
        label_visibility="visible",
    )
    st.divider()
    st.markdown("**Dataset**")
    st.write("Penmanshiel wind farm")
    st.write("SCADA · 2017")
    st.markdown("**Forecast horizons**")
    st.write("10 minutes · 1 hour")
    st.divider()
    st.caption("Academic project dashboard")

st.markdown("""
<div class="hero">
  <div class="eyebrow">RENEWABLE ENERGY · MACHINE LEARNING · TIME SERIES</div>
  <h1>Wind Power Forecasting</h1>
  <p>A comparative study of temporal and graph-based models using Penmanshiel wind-farm SCADA data.</p>
</div>
""", unsafe_allow_html=True)

if page == "Overview":
    st.markdown("### Research at a glance")
    st.markdown('<span class="pill">Real SCADA dataset</span><span class="pill">6 forecasting models</span><span class="pill">2 horizons</span><span class="pill">3-seed averages</span>', unsafe_allow_html=True)
    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Forecast horizons", "2")
    c2.metric("Models evaluated", "6")
    c3.metric("Evaluation runs", "3 seeds")
    c4.metric("Dataset year", "2017")

    st.markdown("### Best observed results")
    short = df[df["Forecast horizon"] == "10 min"]
    long = df[df["Forecast horizon"] == "1 hour"]
    s1 = short.loc[short["MAE (kW)"].idxmin()]
    s2 = short.loc[short["RMSE (kW)"].idxmin()]
    l1 = long.loc[long["MAE (kW)"].idxmin()]
    l2 = long.loc[long["RMSE (kW)"].idxmin()]
    a, b = st.columns(2)
    with a:
        st.markdown("#### 10-minute forecast")
        st.metric("Lowest MAE", f'{s1["MAE (kW)"]:.2f} kW', s1["Model"])
        st.metric("Lowest RMSE", f'{s2["RMSE (kW)"]:.2f} kW', s2["Model"])
        st.caption(f'Best R²: {short.loc[short["R²"].idxmax(), "R²"]:.3f} — {short.loc[short["R²"].idxmax(), "Model"]}')
    with b:
        st.markdown("#### 1-hour forecast")
        st.metric("Lowest MAE", f'{l1["MAE (kW)"]:.2f} kW', l1["Model"])
        st.metric("Lowest RMSE", f'{l2["RMSE (kW)"]:.2f} kW', l2["Model"])
        st.caption(f'Best R²: {long.loc[long["R²"].idxmax(), "R²"]:.3f} — {long.loc[long["R²"].idxmax(), "Model"]}')

    st.info(
        "Interpretation: Persistence gives the lowest MAE at both horizons, "
        "while LSTM gives the lowest RMSE and highest R². The graph-based "
        "models did not outperform LSTM on these reported aggregate metrics."
    )
    st.markdown("### Study summary")
    st.write(
        "This project compares a persistence baseline, LSTM, static-graph STGCN, "
        "dynamic-graph variants, and a wake-graph multi-scale variant for short-term "
        "wind-power forecasting."
    )

elif page == "Model Comparison":
    st.markdown("### Compare forecasting models")
    horizon = st.selectbox("Select forecast horizon", ["10 min", "1 hour"])
    metric = st.selectbox("Select evaluation metric", ["MAE (kW)", "RMSE (kW)", "R", "R²"])
    view = df[df["Forecast horizon"] == horizon].copy().sort_values(metric, ascending=(metric in ["MAE (kW)", "RMSE (kW)"]))
    st.markdown(f"#### {metric} · {horizon}")
    chart_data = view.set_index("Model")[[metric]]
    st.bar_chart(chart_data, height=350)
    st.caption("For MAE and RMSE, lower is better. For R and R², higher is better.")
    st.markdown("#### Complete metrics")
    st.dataframe(
        view.style.format({
            "MAE (kW)": "{:.2f}", "RMSE (kW)": "{:.2f}",
            "R": "{:.3f}", "R²": "{:.3f}",
        }),
        use_container_width=True,
        hide_index=True,
    )
    st.download_button(
        "⬇️ Download results as CSV",
        data=df.to_csv(index=False).encode("utf-8"),
        file_name="wind_forecasting_results.csv",
        mime="text/csv",
    )

elif page == "Research Methodology":
    st.markdown("### Research workflow")
    steps = [
        ("01 · Data", "Penmanshiel wind-farm SCADA data from 2017."),
        ("02 · Cleaning", "Data checks and preparation before model training."),
        ("03 · Temporal modelling", "LSTM learns patterns from historical time windows."),
        ("04 · Graph modelling", "STGCN and graph variants represent relationships between turbines."),
        ("05 · Forecasting", "Evaluate 10-minute and 1-hour ahead forecasts."),
        ("06 · Evaluation", "Compare MAE, RMSE, correlation (R), and R² across three seeds."),
    ]
    for heading, detail in steps:
        with st.container(border=True):
            st.markdown(f"**{heading}**")
            st.write(detail)

    st.markdown("### Models included")
    st.dataframe(pd.DataFrame({
        "Model": [
            "Persistence", "LSTM", "STGCN static graph",
            "Dynamic graph", "Dynamic graph + multi-scale",
            "Wake graph + multi-scale",
        ],
        "Model family": [
            "Baseline", "Temporal neural network", "Spatio-temporal graph network",
            "Dynamic graph", "Dynamic graph + temporal scales",
            "Wake-informed graph + temporal scales",
        ],
    }), use_container_width=True, hide_index=True)

    st.warning(
        "Research transparency: this notebook is a simplified re-implementation, "
        "not the original paper authors' code. The current implementation does not "
        "use GPT-4o-mini/LLM for graph generation. Describe the graph construction "
        "according to the actual notebook implementation."
    )

elif page == "About & Notebook":
    st.markdown("### About this project")
    st.write(
        "An academic wind-power forecasting project focused on comparing "
        "time-series and graph-based approaches using real wind-farm SCADA data."
    )
    st.markdown("### Project resources")
    if NOTEBOOK_URL.strip():
        st.link_button("📓 Open Google Colab / GitHub Notebook", NOTEBOOK_URL, use_container_width=True)
    else:
        st.warning(
            "Notebook link abhi add nahi hua hai. Notebook ko GitHub par upload "
            "karne ke baad code ke top par NOTEBOOK_URL mein uska public URL paste karein."
        )
    st.markdown("### Evaluation definitions")
    st.write("- **MAE:** Average absolute forecasting error, in kW. Lower is better.")
    st.write("- **RMSE:** Root mean squared error, in kW; larger errors receive more weight. Lower is better.")
    st.write("- **R:** Correlation between actual and predicted values. Closer to 1 is stronger positive correlation.")
    st.write("- **R²:** Coefficient of determination. Higher is generally better.")
    st.markdown("### Important limitation")
    st.write(
        "This dashboard presents the reported evaluation results. It does not "
        "retrain the models or generate new live forecasts. The notebook must be "
        "opened separately to inspect the analysis and experiments."
    )

st.divider()
st.markdown(
    '<div class="small-muted">Wind Power Forecasting Research Dashboard · '
    'Penmanshiel SCADA 2017 · Results shown are reported experiment averages.</div>',
    unsafe_allow_html=True,
)

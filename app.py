# import streamlit as st
# import joblib
# import numpy as np
# import time

# # ── Page config ──────────────────────────────────────────────────────────────
# st.set_page_config(
#     page_title="DiabetIQ · Risk Predictor",
#     page_icon="🩸",
#     layout="wide",
#     initial_sidebar_state="collapsed",
# )

# # ── Load model ────────────────────────────────────────────────────────────────
# @st.cache_resource
# def load_model():
#     import warnings
#     with warnings.catch_warnings():
#         warnings.simplefilter("ignore")
#         return joblib.load("naive_model.pkl")

# model = load_model()

# # ── Global CSS ────────────────────────────────────────────────────────────────
# st.markdown("""
# <style>
# @import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Space+Mono:wght@400;700&display=swap');

# /* ── Root palette */
# :root {
#   --bg:        #05080f;
#   --surface:   #0d1322;
#   --border:    #1c2740;
#   --accent1:   #e63d6f;   /* hot pink */
#   --accent2:   #ff8c42;   /* vivid orange */
#   --accent3:   #38e8c5;   /* electric teal */
#   --accent4:   #a78bfa;   /* violet */
#   --text:      #e8eaf0;
#   --muted:     #6b7a99;
#   --safe:      #2adc88;
#   --danger:    #e63d6f;
# }

# /* ── Global reset */
# html, body, [class*="css"] {
#   font-family: 'Space Mono', monospace;
#   background-color: var(--bg) !important;
#   color: var(--text) !important;
# }

# /* ── Hide Streamlit chrome */
# #MainMenu, footer, header { visibility: hidden; }
# .block-container { padding: 0 !important; max-width: 100% !important; }

# /* ── Animated mesh background */
# body::before {
#   content: "";
#   position: fixed; inset: 0; z-index: 0;
#   background:
#     radial-gradient(ellipse 60% 50% at 10% 20%, rgba(230,61,111,.18) 0%, transparent 70%),
#     radial-gradient(ellipse 50% 60% at 90% 80%, rgba(56,232,197,.13) 0%, transparent 70%),
#     radial-gradient(ellipse 40% 40% at 50% 50%, rgba(167,139,250,.08) 0%, transparent 70%);
#   animation: meshShift 8s ease-in-out infinite alternate;
#   pointer-events: none;
# }
# @keyframes meshShift {
#   0%   { filter: hue-rotate(0deg)   brightness(1); }
#   100% { filter: hue-rotate(25deg)  brightness(1.1); }
# }

# /* ── Scrollable main wrapper */
# .main-wrap {
#   position: relative; z-index: 1;
#   padding: 2.5rem 3rem 4rem;
# }

# /* ── Hero header */
# .hero {
#   display: flex; align-items: center; gap: 1.2rem;
#   margin-bottom: 0.4rem;
# }
# .hero-icon {
#   font-size: 3rem;
#   animation: pulse 2.4s ease-in-out infinite;
# }
# @keyframes pulse {
#   0%,100% { transform: scale(1);   filter: drop-shadow(0 0 6px var(--accent1)); }
#   50%      { transform: scale(1.12); filter: drop-shadow(0 0 18px var(--accent1)); }
# }
# .hero-title {
#   font-family: 'Syne', sans-serif;
#   font-size: 3rem; font-weight: 800; line-height: 1;
#   background: linear-gradient(135deg, var(--accent1) 0%, var(--accent2) 40%, var(--accent3) 100%);
#   -webkit-background-clip: text; -webkit-text-fill-color: transparent;
# }
# .hero-sub {
#   font-size: .78rem; color: var(--muted); letter-spacing: .12em; text-transform: uppercase;
#   margin-top: .35rem;
# }

# /* ── Divider */
# .fancy-divider {
#   height: 2px; border: none; margin: 1.6rem 0;
#   background: linear-gradient(90deg, var(--accent1), var(--accent2), var(--accent3), var(--accent4), transparent);
# }

# /* ── Stats bar */
# .stats-row {
#   display: flex; gap: 1rem; margin-bottom: 2rem; flex-wrap: wrap;
# }
# .stat-card {
#   flex: 1; min-width: 130px;
#   background: var(--surface);
#   border: 1px solid var(--border);
#   border-radius: 14px; padding: 1rem 1.2rem;
#   position: relative; overflow: hidden;
#   animation: fadeSlideIn .6s ease both;
# }
# .stat-card::before {
#   content: "";
#   position: absolute; top: 0; left: 0; right: 0; height: 3px;
# }
# .stat-card:nth-child(1)::before { background: var(--accent1); }
# .stat-card:nth-child(2)::before { background: var(--accent2); }
# .stat-card:nth-child(3)::before { background: var(--accent3); }
# .stat-card:nth-child(4)::before { background: var(--accent4); }
# .stat-label { font-size: .65rem; color: var(--muted); text-transform: uppercase; letter-spacing: .1em; }
# .stat-val { font-family: 'Syne', sans-serif; font-size: 1.6rem; font-weight: 800; margin-top: .2rem; }

# @keyframes fadeSlideIn {
#   from { opacity: 0; transform: translateY(14px); }
#   to   { opacity: 1; transform: translateY(0); }
# }

# /* ── Section label */
# .section-label {
#   font-size: .65rem; text-transform: uppercase; letter-spacing: .18em;
#   color: var(--accent3); margin-bottom: .9rem; font-weight: 700;
# }

# /* ── Input grid card */
# .input-card {
#   background: var(--surface);
#   border: 1px solid var(--border);
#   border-radius: 16px;
#   padding: 1.6rem 1.8rem;
#   margin-bottom: 1.4rem;
#   position: relative; overflow: hidden;
# }
# .input-card-title {
#   font-family: 'Syne', sans-serif; font-size: 1.1rem; font-weight: 700;
#   margin-bottom: 1rem;
# }

# /* ── Streamlit number input override */
# .stNumberInput > div > div > input {
#   background: #111827 !important;
#   border: 1px solid var(--border) !important;
#   border-radius: 10px !important;
#   color: var(--text) !important;
#   font-family: 'Space Mono', monospace !important;
#   font-size: .9rem !important;
#   padding: .5rem .8rem !important;
#   transition: border-color .2s;
# }
# .stNumberInput > div > div > input:focus {
#   border-color: var(--accent3) !important;
#   box-shadow: 0 0 0 2px rgba(56,232,197,.2) !important;
# }
# .stNumberInput label { color: var(--muted) !important; font-size: .75rem !important; text-transform: uppercase; letter-spacing: .08em; }

# /* ── Slider override */
# .stSlider > div > div > div > div { background: var(--accent3) !important; }
# .stSlider label { color: var(--muted) !important; font-size: .75rem !important; text-transform: uppercase; }

# /* ── Predict button */
# .stButton > button {
#   width: 100%; padding: 1rem 0 !important;
#   font-family: 'Syne', sans-serif !important;
#   font-size: 1.1rem !important; font-weight: 800 !important;
#   letter-spacing: .05em !important;
#   border: none !important; border-radius: 14px !important;
#   background: linear-gradient(135deg, var(--accent1), var(--accent2)) !important;
#   color: #fff !important;
#   cursor: pointer !important;
#   transition: transform .15s, box-shadow .15s !important;
#   box-shadow: 0 4px 24px rgba(230,61,111,.4) !important;
# }
# .stButton > button:hover {
#   transform: translateY(-2px) !important;
#   box-shadow: 0 8px 32px rgba(230,61,111,.55) !important;
# }
# .stButton > button:active { transform: translateY(0px) !important; }

# /* ── Result card */
# .result-wrap { margin-top: 1.5rem; }
# .result-card {
#   border-radius: 20px; padding: 2rem 2.2rem;
#   border: 1.5px solid;
#   position: relative; overflow: hidden;
#   animation: popIn .45s cubic-bezier(.175,.885,.32,1.275) both;
# }
# @keyframes popIn {
#   from { opacity: 0; transform: scale(.92); }
#   to   { opacity: 1; transform: scale(1); }
# }
# .result-card.safe {
#   background: linear-gradient(135deg, rgba(42,220,136,.08), rgba(56,232,197,.05));
#   border-color: var(--safe);
# }
# .result-card.danger {
#   background: linear-gradient(135deg, rgba(230,61,111,.1), rgba(255,140,66,.06));
#   border-color: var(--danger);
# }
# .result-icon { font-size: 3rem; line-height: 1; }
# .result-verdict {
#   font-family: 'Syne', sans-serif; font-size: 2rem; font-weight: 800; margin-top: .5rem;
# }
# .result-verdict.safe  { color: var(--safe); }
# .result-verdict.danger { color: var(--danger); }
# .result-detail { color: var(--muted); font-size: .8rem; margin-top: .4rem; }

# /* ── Probability bar */
# .prob-row { display: flex; gap: .8rem; align-items: center; margin-top: 1.2rem; }
# .prob-label { font-size: .7rem; color: var(--muted); width: 70px; flex-shrink: 0; }
# .prob-bar-bg { flex: 1; height: 10px; background: var(--border); border-radius: 99px; overflow: hidden; }
# .prob-bar-fill { height: 100%; border-radius: 99px; transition: width .6s ease; }
# .prob-val { font-size: .75rem; font-weight: 700; width: 44px; text-align: right; flex-shrink: 0; }

# /* ── Feature importance mini-chart */
# .feat-bars { margin-top: 1.4rem; }
# .feat-row { display: flex; align-items: center; gap: .6rem; margin-bottom: .55rem; }
# .feat-name { font-size: .7rem; color: var(--muted); width: 160px; flex-shrink: 0; text-align: right; }
# .feat-bar-bg { flex: 1; height: 7px; background: var(--border); border-radius: 99px; overflow: hidden; }
# .feat-bar-fill { height: 100%; border-radius: 99px; }
# .feat-val { font-size: .68rem; color: var(--text); width: 38px; text-align: right; flex-shrink: 0; }

# /* ── Separator tag */
# .tag {
#   display: inline-block; padding: .18rem .65rem;
#   border-radius: 99px; font-size: .65rem; font-weight: 700;
#   text-transform: uppercase; letter-spacing: .1em; margin-right: .4rem;
# }
# .tag-model { background: rgba(167,139,250,.15); color: var(--accent4); border: 1px solid rgba(167,139,250,.3); }
# .tag-features { background: rgba(56,232,197,.1); color: var(--accent3); border: 1px solid rgba(56,232,197,.3); }
# </style>
# """, unsafe_allow_html=True)

# # ── Model metadata ────────────────────────────────────────────────────────────
# FEATURES = list(model.feature_names_in_)
# CLASSES   = model.classes_.tolist()
# PRIORS    = model.class_prior_
# MEANS     = model.theta_   # shape (2, 8)
# VARS      = model.var_

# # Typical clinical ranges for sliders
# RANGES = {
#     "Pregnancies":              (0,  17,  3),
#     "Glucose":                  (44, 199, 120),
#     "BloodPressure":            (24, 122, 70),
#     "SkinThickness":            (7,  99,  23),
#     "Insulin":                  (14, 846, 79),
#     "BMI":                      (18, 67,  32),
#     "DiabetesPedigreeFunction": (0.08, 2.42, 0.47),
#     "Age":                      (21, 81, 33),
# }

# FEAT_LABELS = {
#     "Pregnancies":              "Pregnancies",
#     "Glucose":                  "Glucose (mg/dL)",
#     "BloodPressure":            "Blood Pressure (mmHg)",
#     "SkinThickness":            "Skin Thickness (mm)",
#     "Insulin":                  "Insulin (µU/mL)",
#     "BMI":                      "BMI (kg/m²)",
#     "DiabetesPedigreeFunction": "Diabetes Pedigree Fn",
#     "Age":                      "Age (years)",
# }

# FEAT_ICONS = {
#     "Pregnancies": "🤰",
#     "Glucose": "🍬",
#     "BloodPressure": "💓",
#     "SkinThickness": "📏",
#     "Insulin": "💉",
#     "BMI": "⚖️",
#     "DiabetesPedigreeFunction": "🧬",
#     "Age": "🎂",
# }

# # ── Layout ────────────────────────────────────────────────────────────────────
# st.markdown('<div class="main-wrap">', unsafe_allow_html=True)

# # Hero
# st.markdown("""
# <div class="hero">
#   <div class="hero-icon">🩸</div>
#   <div>
#     <div class="hero-title">DiabetIQ</div>
#     <div class="hero-sub">Gaussian Naïve Bayes · Diabetes Risk Predictor</div>
#   </div>
# </div>
# <hr class="fancy-divider">
# """, unsafe_allow_html=True)

# # Model stats bar
# class0_pct = f"{PRIORS[0]*100:.1f}%"
# class1_pct = f"{PRIORS[1]*100:.1f}%"
# st.markdown(f"""
# <div class="stats-row">
#   <div class="stat-card">
#     <div class="stat-label">Model</div>
#     <div class="stat-val" style="color:var(--accent4)">GaussianNB</div>
#   </div>
#   <div class="stat-card">
#     <div class="stat-label">Features</div>
#     <div class="stat-val" style="color:var(--accent2)">{len(FEATURES)}</div>
#   </div>
#   <div class="stat-card">
#     <div class="stat-label">No Diabetes Prior</div>
#     <div class="stat-val" style="color:var(--safe)">{class0_pct}</div>
#   </div>
#   <div class="stat-card">
#     <div class="stat-label">Diabetes Prior</div>
#     <div class="stat-val" style="color:var(--danger)">{class1_pct}</div>
#   </div>
# </div>
# """, unsafe_allow_html=True)

# # Tags
# st.markdown("""
# <span class="tag tag-model">sklearn v1.6.1</span>
# <span class="tag tag-features">PIMA Indians Dataset</span>
# """, unsafe_allow_html=True)

# st.markdown("<div style='height:1.5rem'></div>", unsafe_allow_html=True)

# # ── Two-column layout ─────────────────────────────────────────────────────────
# col_input, col_result = st.columns([1, 1], gap="large")

# with col_input:
#     st.markdown('<div class="section-label">⚙ Patient Parameters</div>', unsafe_allow_html=True)

#     vals = {}

#     # Group 1: Metabolic
#     st.markdown('<div class="input-card">', unsafe_allow_html=True)
#     st.markdown('<div class="input-card-title">🍬 Metabolic Indicators</div>', unsafe_allow_html=True)
#     c1, c2 = st.columns(2)
#     with c1:
#         mn, mx, df = RANGES["Glucose"]
#         vals["Glucose"] = st.number_input("Glucose (mg/dL)", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     with c2:
#         mn, mx, df = RANGES["Insulin"]
#         vals["Insulin"] = st.number_input("Insulin (µU/mL)", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     mn, mx, df = RANGES["BMI"]
#     vals["BMI"] = st.slider("BMI (kg/m²)", min_value=float(mn), max_value=float(mx), value=float(df), step=0.1)
#     st.markdown('</div>', unsafe_allow_html=True)

#     # Group 2: Vitals
#     st.markdown('<div class="input-card">', unsafe_allow_html=True)
#     st.markdown('<div class="input-card-title">💓 Vitals & Physical</div>', unsafe_allow_html=True)
#     c1, c2 = st.columns(2)
#     with c1:
#         mn, mx, df = RANGES["BloodPressure"]
#         vals["BloodPressure"] = st.number_input("Blood Pressure (mmHg)", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     with c2:
#         mn, mx, df = RANGES["SkinThickness"]
#         vals["SkinThickness"] = st.number_input("Skin Thickness (mm)", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     st.markdown('</div>', unsafe_allow_html=True)

#     # Group 3: Demographic & Hereditary
#     st.markdown('<div class="input-card">', unsafe_allow_html=True)
#     st.markdown('<div class="input-card-title">🧬 Demographic & Hereditary</div>', unsafe_allow_html=True)
#     c1, c2 = st.columns(2)
#     with c1:
#         mn, mx, df = RANGES["Pregnancies"]
#         vals["Pregnancies"] = st.number_input("Pregnancies", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     with c2:
#         mn, mx, df = RANGES["Age"]
#         vals["Age"] = st.number_input("Age (years)", min_value=float(mn), max_value=float(mx), value=float(df), step=1.0)
#     mn, mx, df = RANGES["DiabetesPedigreeFunction"]
#     vals["DiabetesPedigreeFunction"] = st.slider("Diabetes Pedigree Function", min_value=mn, max_value=mx, value=df, step=0.01)
#     st.markdown('</div>', unsafe_allow_html=True)

#     predict_btn = st.button("🔮  Run Risk Prediction", use_container_width=True)

# # ── Result column ─────────────────────────────────────────────────────────────
# with col_result:
#     st.markdown('<div class="section-label">📊 Risk Analysis</div>', unsafe_allow_html=True)

#     if predict_btn:
#         with st.spinner(""):
#             time.sleep(0.4)   # subtle drama

#         X = np.array([[vals[f] for f in FEATURES]])
#         pred  = model.predict(X)[0]
#         proba = model.predict_proba(X)[0]   # [P(0), P(1)]

#         p_safe   = proba[0]
#         p_danger = proba[1]

#         is_diabetes = (pred == 1)
#         verdict_cls = "danger" if is_diabetes else "safe"
#         verdict_txt = "Diabetes Risk Detected" if is_diabetes else "Low Risk Detected"
#         verdict_ico = "⚠️" if is_diabetes else "✅"
#         advice = (
#             "High probability of diabetes. Please consult a healthcare professional."
#             if is_diabetes else
#             "Profile suggests low diabetes risk. Maintain a healthy lifestyle."
#         )

#         st.markdown(f"""
# <div class="result-wrap">
#   <div class="result-card {verdict_cls}">
#     <div class="result-icon">{verdict_ico}</div>
#     <div class="result-verdict {verdict_cls}">{verdict_txt}</div>
#     <div class="result-detail">{advice}</div>

#     <div class="prob-row" style="margin-top:1.4rem">
#       <div class="prob-label">No Diabetes</div>
#       <div class="prob-bar-bg">
#         <div class="prob-bar-fill" style="width:{p_safe*100:.1f}%; background: linear-gradient(90deg,#2adc88,#38e8c5);"></div>
#       </div>
#       <div class="prob-val" style="color:var(--safe)">{p_safe*100:.1f}%</div>
#     </div>
#     <div class="prob-row">
#       <div class="prob-label">Diabetes</div>
#       <div class="prob-bar-bg">
#         <div class="prob-bar-fill" style="width:{p_danger*100:.1f}%; background: linear-gradient(90deg,#e63d6f,#ff8c42);"></div>
#       </div>
#       <div class="prob-val" style="color:var(--danger)">{p_danger*100:.1f}%</div>
#     </div>
#   </div>
# </div>
# """, unsafe_allow_html=True)

#         # ── Feature deviation chart ────────────────────────────────────────────
#         st.markdown('<div style="height:1.2rem"></div>', unsafe_allow_html=True)
#         st.markdown('<div class="section-label">🔬 Feature Deviation from Class Mean</div>', unsafe_allow_html=True)

#         # Compare user values vs the predicted-class mean, normalised by std
#         class_idx = int(pred)
#         class_mean = MEANS[class_idx]
#         class_std  = np.sqrt(VARS[class_idx])

#         deviations = []
#         for i, feat in enumerate(FEATURES):
#             user_val  = vals[feat]
#             z = (user_val - class_mean[i]) / (class_std[i] + 1e-9)
#             deviations.append((feat, z, user_val))

#         # Normalise bar widths
#         max_abs = max(abs(d[1]) for d in deviations) + 1e-9

#         GRAD_COLORS = [
#             ("linear-gradient(90deg,#e63d6f,#a78bfa)", "linear-gradient(90deg,#38e8c5,#a78bfa)"),
#             ("linear-gradient(90deg,#ff8c42,#e63d6f)", "linear-gradient(90deg,#2adc88,#38e8c5)"),
#             ("linear-gradient(90deg,#a78bfa,#ff8c42)", "linear-gradient(90deg,#a78bfa,#2adc88)"),
#             ("linear-gradient(90deg,#e63d6f,#ff8c42)", "linear-gradient(90deg,#38e8c5,#2adc88)"),
#         ]

#         bars_html = '<div class="feat-bars">'
#         for i, (feat, z, uval) in enumerate(deviations):
#             width = abs(z) / max_abs * 100
#             grad  = GRAD_COLORS[i % len(GRAD_COLORS)][0 if z > 0 else 1]
#             icon  = FEAT_ICONS.get(feat, "•")
#             label = FEAT_LABELS.get(feat, feat)
#             bars_html += f"""
# <div class="feat-row">
#   <div class="feat-name">{icon} {label}</div>
#   <div class="feat-bar-bg">
#     <div class="feat-bar-fill" style="width:{width:.1f}%; background:{grad};"></div>
#   </div>
#   <div class="feat-val">{uval:.2f}</div>
# </div>"""
#         bars_html += "</div>"
#         st.markdown(bars_html, unsafe_allow_html=True)

#     else:
#         # Placeholder
#         st.markdown("""
# <div style="
#   background:var(--surface); border:1px dashed var(--border);
#   border-radius:20px; padding:3rem 2rem; text-align:center; margin-top:.4rem;
# ">
#   <div style="font-size:3.5rem; opacity:.4">🔮</div>
#   <div style="font-family:'Syne',sans-serif; font-size:1.2rem; color:var(--muted); margin-top:.8rem;">
#     Enter patient parameters<br>and hit <strong style="color:var(--accent1)">Run Risk Prediction</strong>
#   </div>
# </div>
# """, unsafe_allow_html=True)

#         # Model internals teaser
#         st.markdown('<div style="height:1.5rem"></div>', unsafe_allow_html=True)
#         st.markdown('<div class="section-label">📐 Class Means (Model Internals)</div>', unsafe_allow_html=True)

#         means_html = '<div class="feat-bars">'
#         max_mean = max(max(MEANS[0]), max(MEANS[1])) + 1e-9
#         for i, feat in enumerate(FEATURES):
#             icon  = FEAT_ICONS.get(feat, "•")
#             label = FEAT_LABELS.get(feat, feat)
#             w0 = MEANS[0][i] / max_mean * 100
#             w1 = MEANS[1][i] / max_mean * 100
#             means_html += f"""
# <div class="feat-row">
#   <div class="feat-name">{icon} {label}</div>
#   <div class="feat-bar-bg">
#     <div class="feat-bar-fill" style="width:{w0:.1f}%; background:linear-gradient(90deg,#2adc88,#38e8c5);"></div>
#   </div>
#   <div class="feat-val" style="color:var(--safe)">{MEANS[0][i]:.1f}</div>
# </div>
# <div class="feat-row" style="margin-top:-.35rem">
#   <div class="feat-name" style="visibility:hidden">{label}</div>
#   <div class="feat-bar-bg">
#     <div class="feat-bar-fill" style="width:{w1:.1f}%; background:linear-gradient(90deg,#e63d6f,#ff8c42);"></div>
#   </div>
#   <div class="feat-val" style="color:var(--danger)">{MEANS[1][i]:.1f}</div>
# </div>"""
#         means_html += """
# <div style="margin-top:.8rem; font-size:.65rem; color:var(--muted)">
#   <span style="color:var(--safe)">■</span> Class 0 (No Diabetes) &nbsp;&nbsp;
#   <span style="color:var(--danger)">■</span> Class 1 (Diabetes)
# </div></div>"""
#         st.markdown(means_html, unsafe_allow_html=True)

# st.markdown('</div>', unsafe_allow_html=True)  # close main-wrap

import streamlit as st
import streamlit.components.v1 as components
import joblib
import numpy as np
import warnings

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="DiabetIQ · Risk Predictor",
    page_icon="🩸",
    layout="wide",
    initial_sidebar_state="collapsed",
)

# ── Load model ────────────────────────────────────────────────────────────────
@st.cache_resource
def load_model():
    with warnings.catch_warnings():
        warnings.simplefilter("ignore")
        return joblib.load("naive_model.pkl")

model    = load_model()
FEATURES = list(model.feature_names_in_)
PRIORS   = model.class_prior_
MEANS    = model.theta_
VARS     = model.var_

FEAT_LABELS = {
    "Pregnancies":              "Pregnancies",
    "Glucose":                  "Glucose (mg/dL)",
    "BloodPressure":            "Blood Pressure",
    "SkinThickness":            "Skin Thickness",
    "Insulin":                  "Insulin (µU/mL)",
    "BMI":                      "BMI (kg/m²)",
    "DiabetesPedigreeFunction": "Pedigree Fn",
    "Age":                      "Age (years)",
}
FEAT_ICONS = {
    "Pregnancies":"🤰","Glucose":"🍬","BloodPressure":"💓",
    "SkinThickness":"📏","Insulin":"💉","BMI":"⚖️",
    "DiabetesPedigreeFunction":"🧬","Age":"🎂",
}
GRAD_COLORS = [
    ("linear-gradient(90deg,#e63d6f,#a78bfa)", "linear-gradient(90deg,#38e8c5,#a78bfa)"),
    ("linear-gradient(90deg,#ff8c42,#e63d6f)", "linear-gradient(90deg,#2adc88,#38e8c5)"),
    ("linear-gradient(90deg,#a78bfa,#ff8c42)", "linear-gradient(90deg,#a78bfa,#2adc88)"),
    ("linear-gradient(90deg,#e63d6f,#ff8c42)", "linear-gradient(90deg,#38e8c5,#2adc88)"),
]

# ── Static CSS (no dynamic values — safe for st.markdown) ────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Syne:wght@400;700;800&family=Space+Mono:wght@400;700&display=swap');

html, body, [class*="css"] {
  font-family: 'Space Mono', monospace;
  background-color: #05080f !important;
  color: #e8eaf0 !important;
}
#MainMenu, footer, header { visibility: hidden; }
.block-container { padding: 1.5rem 2rem 3rem !important; max-width: 100% !important; }

body::before {
  content: "";
  position: fixed; inset: 0; z-index: 0;
  background:
    radial-gradient(ellipse 60% 50% at 10% 20%, rgba(230,61,111,.18) 0%, transparent 70%),
    radial-gradient(ellipse 50% 60% at 90% 80%, rgba(56,232,197,.13) 0%, transparent 70%);
  animation: meshShift 8s ease-in-out infinite alternate;
  pointer-events: none;
}
@keyframes meshShift {
  0%   { filter: hue-rotate(0deg)  brightness(1);   }
  100% { filter: hue-rotate(25deg) brightness(1.1); }
}

.hero { display:flex; align-items:center; gap:1.2rem; margin-bottom:.4rem; }
.hero-icon { font-size:3rem; animation:pulse 2.4s ease-in-out infinite; }
@keyframes pulse {
  0%,100% { transform:scale(1);    filter:drop-shadow(0 0 6px #e63d6f); }
  50%      { transform:scale(1.12); filter:drop-shadow(0 0 18px #e63d6f); }
}
.hero-title {
  font-family:'Syne',sans-serif; font-size:3rem; font-weight:800; line-height:1;
  background:linear-gradient(135deg,#e63d6f 0%,#ff8c42 40%,#38e8c5 100%);
  -webkit-background-clip:text; -webkit-text-fill-color:transparent;
}
.hero-sub { font-size:.78rem; color:#6b7a99; letter-spacing:.12em; text-transform:uppercase; margin-top:.35rem; }

hr.divider {
  height:2px; border:none; margin:1.4rem 0;
  background:linear-gradient(90deg,#e63d6f,#ff8c42,#38e8c5,#a78bfa,transparent);
}

.stats-row { display:flex; gap:1rem; margin-bottom:1.6rem; flex-wrap:wrap; }
.stat-card {
  flex:1; min-width:120px; background:#0d1322; border:1px solid #1c2740;
  border-radius:14px; padding:.9rem 1.1rem; position:relative; overflow:hidden;
}
.stat-card::before { content:""; position:absolute; top:0; left:0; right:0; height:3px; }
.stat-card:nth-child(1)::before { background:#e63d6f; }
.stat-card:nth-child(2)::before { background:#ff8c42; }
.stat-card:nth-child(3)::before { background:#38e8c5; }
.stat-card:nth-child(4)::before { background:#a78bfa; }
.stat-label { font-size:.63rem; color:#6b7a99; text-transform:uppercase; letter-spacing:.1em; }
.stat-val   { font-family:'Syne',sans-serif; font-size:1.5rem; font-weight:800; margin-top:.15rem; }

.section-label { font-size:.63rem; text-transform:uppercase; letter-spacing:.18em; color:#38e8c5; margin-bottom:.8rem; font-weight:700; }

.input-card {
  background:#0d1322; border:1px solid #1c2740;
  border-radius:16px; padding:1.3rem 1.5rem; margin-bottom:1.1rem;
}
.input-card-title { font-family:'Syne',sans-serif; font-size:.95rem; font-weight:700; margin-bottom:.75rem; }

.stNumberInput > div > div > input {
  background:#111827 !important; border:1px solid #1c2740 !important;
  border-radius:10px !important; color:#e8eaf0 !important;
  font-family:'Space Mono',monospace !important; font-size:.83rem !important;
}
.stNumberInput > div > div > input:focus {
  border-color:#38e8c5 !important; box-shadow:0 0 0 2px rgba(56,232,197,.2) !important;
}
.stNumberInput label, .stSlider label {
  color:#6b7a99 !important; font-size:.7rem !important;
  text-transform:uppercase !important; letter-spacing:.08em !important;
}
.stSlider > div > div > div > div { background:#38e8c5 !important; }

.stButton > button {
  width:100%; padding:.85rem 0 !important;
  font-family:'Syne',sans-serif !important; font-size:1rem !important; font-weight:800 !important;
  border:none !important; border-radius:14px !important;
  background:linear-gradient(135deg,#e63d6f,#ff8c42) !important;
  color:#fff !important; cursor:pointer !important;
  box-shadow:0 4px 24px rgba(230,61,111,.4) !important;
  transition:transform .15s, box-shadow .15s !important;
}
.stButton > button:hover {
  transform:translateY(-2px) !important;
  box-shadow:0 8px 32px rgba(230,61,111,.55) !important;
}

.tag {
  display:inline-block; padding:.18rem .6rem; border-radius:99px;
  font-size:.62rem; font-weight:700; text-transform:uppercase; letter-spacing:.1em; margin-right:.35rem;
}
.tag-m { background:rgba(167,139,250,.15); color:#a78bfa; border:1px solid rgba(167,139,250,.3); }
.tag-f { background:rgba(56,232,197,.10);  color:#38e8c5; border:1px solid rgba(56,232,197,.3); }
</style>
""", unsafe_allow_html=True)

# ── Hero ──────────────────────────────────────────────────────────────────────
st.markdown("""
<div class="hero">
  <div class="hero-icon">🩸</div>
  <div>
    <div class="hero-title">DiabetIQ</div>
    <div class="hero-sub">Gaussian Naïve Bayes · Diabetes Risk Predictor</div>
  </div>
</div>
<hr class="divider">
""", unsafe_allow_html=True)

# ── Stats bar ─────────────────────────────────────────────────────────────────
st.markdown(
    '<div class="stats-row">'
    '<div class="stat-card"><div class="stat-label">Model</div><div class="stat-val" style="color:#a78bfa">GaussianNB</div></div>'
    '<div class="stat-card"><div class="stat-label">Features</div><div class="stat-val" style="color:#ff8c42">' + str(len(FEATURES)) + '</div></div>'
    '<div class="stat-card"><div class="stat-label">No Diabetes Prior</div><div class="stat-val" style="color:#2adc88">' + str(round(PRIORS[0]*100,1)) + '%</div></div>'
    '<div class="stat-card"><div class="stat-label">Diabetes Prior</div><div class="stat-val" style="color:#e63d6f">' + str(round(PRIORS[1]*100,1)) + '%</div></div>'
    '</div>'
    '<span class="tag tag-m">sklearn GaussianNB</span>'
    '<span class="tag tag-f">PIMA Indians Dataset</span>',
    unsafe_allow_html=True
)

st.markdown("<div style='height:1rem'></div>", unsafe_allow_html=True)

# ── Two-column layout ─────────────────────────────────────────────────────────
col_in, col_out = st.columns([1, 1], gap="large")

with col_in:
    st.markdown('<div class="section-label">⚙ Patient Parameters</div>', unsafe_allow_html=True)
    vals = {}

    # Metabolic
    st.markdown('<div class="input-card"><div class="input-card-title">🍬 Metabolic Indicators</div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a: vals["Glucose"]  = st.number_input("Glucose (mg/dL)",  min_value=44.0,  max_value=199.0, value=120.0, step=1.0)
    with b: vals["Insulin"]  = st.number_input("Insulin (µU/mL)",  min_value=14.0,  max_value=846.0, value=79.0,  step=1.0)
    vals["BMI"] = st.slider("BMI (kg/m²)", min_value=18.0, max_value=67.0, value=32.0, step=0.1)
    st.markdown('</div>', unsafe_allow_html=True)

    # Vitals
    st.markdown('<div class="input-card"><div class="input-card-title">💓 Vitals & Physical</div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a: vals["BloodPressure"]  = st.number_input("Blood Pressure (mmHg)", min_value=24.0, max_value=122.0, value=70.0, step=1.0)
    with b: vals["SkinThickness"]  = st.number_input("Skin Thickness (mm)",   min_value=7.0,  max_value=99.0,  value=23.0, step=1.0)
    st.markdown('</div>', unsafe_allow_html=True)

    # Demographic
    st.markdown('<div class="input-card"><div class="input-card-title">🧬 Demographic & Hereditary</div>', unsafe_allow_html=True)
    a, b = st.columns(2)
    with a: vals["Pregnancies"] = st.number_input("Pregnancies",   min_value=0.0,  max_value=17.0, value=3.0,  step=1.0)
    with b: vals["Age"]         = st.number_input("Age (years)",   min_value=21.0, max_value=81.0, value=33.0, step=1.0)
    vals["DiabetesPedigreeFunction"] = st.slider("Diabetes Pedigree Function", min_value=0.08, max_value=2.42, value=0.47, step=0.01)
    st.markdown('</div>', unsafe_allow_html=True)

    predict_btn = st.button("🔮  Run Risk Prediction", use_container_width=True)

# ── Output column ─────────────────────────────────────────────────────────────
with col_out:
    st.markdown('<div class="section-label">📊 Risk Analysis</div>', unsafe_allow_html=True)

    if predict_btn:
        # ── Inference ─────────────────────────────────────────────────────────
        X      = np.array([[vals[f] for f in FEATURES]])
        pred   = int(model.predict(X)[0])
        proba  = model.predict_proba(X)[0]
        p_no   = round(float(proba[0]) * 100, 1)
        p_yes  = round(float(proba[1]) * 100, 1)

        is_pos      = pred == 1
        verdict_txt = "Diabetes Risk Detected" if is_pos else "Low Risk · No Diabetes"
        verdict_ico = "⚠️" if is_pos else "✅"
        advice      = ("High probability of diabetes. Please consult a healthcare professional."
                       if is_pos else
                       "Profile suggests low diabetes risk. Maintain a healthy lifestyle.")
        card_bg     = "rgba(230,61,111,.09)"  if is_pos else "rgba(42,220,136,.07)"
        card_bdr    = "#e63d6f"               if is_pos else "#2adc88"
        verd_col    = "#e63d6f"               if is_pos else "#2adc88"
        conf_txt    = ("Borderline — seek clinical advice" if abs(p_no - p_yes) < 10
                       else ("High confidence · Positive" if is_pos else "High confidence · Negative"))
        badge_bg    = "rgba(230,61,111,.2)"   if is_pos else "rgba(42,220,136,.2)"

        # ── Feature deviation bars ─────────────────────────────────────────────
        class_mean = MEANS[pred]
        class_std  = np.sqrt(VARS[pred])
        devs = [(f, (vals[f] - class_mean[i]) / (class_std[i] + 1e-9), vals[f])
                for i, f in enumerate(FEATURES)]
        max_abs = max(abs(d[1]) for d in devs) + 1e-9

        dev_html = ""
        for i, (feat, z, uval) in enumerate(devs):
            w     = round(abs(z) / max_abs * 100, 1)
            grad  = GRAD_COLORS[i % len(GRAD_COLORS)][0 if z > 0 else 1]
            icon  = FEAT_ICONS.get(feat, "•")
            label = FEAT_LABELS.get(feat, feat)
            dev_html += (
                "<div style='display:flex;align-items:center;gap:8px;margin-bottom:9px'>"
                  "<div style='font-size:11px;color:#6b7a99;width:130px;flex-shrink:0;text-align:right'>"
                    + icon + " " + label +
                  "</div>"
                  "<div style='flex:1;height:8px;background:#1c2740;border-radius:99px;overflow:hidden'>"
                    "<div style='height:100%;border-radius:99px;"
                    "width:" + str(w) + "%;"
                    "background:" + grad + "'></div>"
                  "</div>"
                  "<div style='font-size:11px;color:#e8eaf0;width:44px;text-align:right'>"
                    + str(round(uval, 2)) +
                  "</div>"
                "</div>"
            )

        # ── Full result widget ─────────────────────────────────────────────────
        html = (
            "<!DOCTYPE html><html><head>"
            "<style>"
            "@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Space+Mono&display=swap');"
            "*{box-sizing:border-box;margin:0;padding:0}"
            "body{background:transparent;font-family:'Space Mono',monospace;color:#e8eaf0}"
            ".card{"
              "border-radius:20px;"
              "border:1.5px solid " + card_bdr + ";"
              "background:" + card_bg + ";"
              "padding:22px 26px;"
              "margin-bottom:18px;"
              "animation:popIn .45s cubic-bezier(.175,.885,.32,1.275) both"
            "}"
            "@keyframes popIn{from{opacity:0;transform:scale(.92)}to{opacity:1;transform:scale(1)}}"
            ".verdict{font-family:'Syne',sans-serif;font-size:26px;font-weight:800;color:" + verd_col + ";margin:8px 0 4px}"
            ".advice{font-size:12px;color:#6b7a99;margin-bottom:16px}"
            ".prob-row{display:flex;align-items:center;gap:10px;margin-top:9px}"
            ".prob-label{font-size:11px;color:#6b7a99;width:90px;flex-shrink:0}"
            ".prob-bg{flex:1;height:11px;background:#1c2740;border-radius:99px;overflow:hidden}"
            ".prob-fill{height:100%;border-radius:99px}"
            ".prob-val{font-size:12px;font-weight:700;width:46px;text-align:right;flex-shrink:0}"
            ".badge{"
              "display:inline-block;margin-top:14px;padding:3px 12px;border-radius:99px;"
              "font-size:10px;font-weight:700;text-transform:uppercase;letter-spacing:.1em;"
              "background:" + badge_bg + ";color:" + verd_col + ";border:1px solid " + card_bdr +
            "}"
            ".sec{font-size:10px;text-transform:uppercase;letter-spacing:.18em;color:#38e8c5;font-weight:700;margin:18px 0 12px}"
            "</style></head><body>"

            "<div class='card'>"
              "<div style='font-size:42px;line-height:1'>" + verdict_ico + "</div>"
              "<div class='verdict'>" + verdict_txt + "</div>"
              "<div class='advice'>" + advice + "</div>"

              "<div class='prob-row'>"
                "<div class='prob-label'>No Diabetes</div>"
                "<div class='prob-bg'>"
                  "<div class='prob-fill' style='width:" + str(p_no) + "%;background:linear-gradient(90deg,#2adc88,#38e8c5)'></div>"
                "</div>"
                "<div class='prob-val' style='color:#2adc88'>" + str(p_no) + "%</div>"
              "</div>"
              "<div class='prob-row'>"
                "<div class='prob-label'>Diabetes</div>"
                "<div class='prob-bg'>"
                  "<div class='prob-fill' style='width:" + str(p_yes) + "%;background:linear-gradient(90deg,#e63d6f,#ff8c42)'></div>"
                "</div>"
                "<div class='prob-val' style='color:#e63d6f'>" + str(p_yes) + "%</div>"
              "</div>"
              "<div class='badge'>" + conf_txt + "</div>"
            "</div>"

            "<div class='sec'>🔬 Feature Deviation from Class Mean</div>"
            + dev_html +
            "</body></html>"
        )

        components.html(html, height=640, scrolling=False)

    else:
        # ── Placeholder: model internals ───────────────────────────────────────
        max_mean = float(max(MEANS[0].max(), MEANS[1].max())) + 1e-9
        m_html = ""
        for i, feat in enumerate(FEATURES):
            icon  = FEAT_ICONS.get(feat, "•")
            label = FEAT_LABELS.get(feat, feat)
            w0    = round(MEANS[0][i] / max_mean * 100, 1)
            w1    = round(MEANS[1][i] / max_mean * 100, 1)
            v0    = round(float(MEANS[0][i]), 1)
            v1    = round(float(MEANS[1][i]), 1)
            m_html += (
                "<div style='display:flex;align-items:center;gap:8px;margin-bottom:8px'>"
                  "<div style='font-size:11px;color:#6b7a99;width:130px;flex-shrink:0;text-align:right'>"
                    + icon + " " + label +
                  "</div>"
                  "<div style='flex:1'>"
                    "<div style='display:flex;align-items:center;gap:6px;margin-bottom:3px'>"
                      "<div style='flex:1;height:6px;background:#1c2740;border-radius:99px;overflow:hidden'>"
                        "<div style='height:100%;border-radius:99px;width:" + str(w0) + "%;background:linear-gradient(90deg,#2adc88,#38e8c5)'></div>"
                      "</div>"
                      "<div style='font-size:10px;color:#2adc88;width:36px;text-align:right'>" + str(v0) + "</div>"
                    "</div>"
                    "<div style='display:flex;align-items:center;gap:6px'>"
                      "<div style='flex:1;height:6px;background:#1c2740;border-radius:99px;overflow:hidden'>"
                        "<div style='height:100%;border-radius:99px;width:" + str(w1) + "%;background:linear-gradient(90deg,#e63d6f,#ff8c42)'></div>"
                      "</div>"
                      "<div style='font-size:10px;color:#e63d6f;width:36px;text-align:right'>" + str(v1) + "</div>"
                    "</div>"
                  "</div>"
                "</div>"
            )

        ph_html = (
            "<!DOCTYPE html><html><head>"
            "<style>"
            "@import url('https://fonts.googleapis.com/css2?family=Syne:wght@700;800&family=Space+Mono&display=swap');"
            "*{box-sizing:border-box;margin:0;padding:0}"
            "body{background:transparent;font-family:'Space Mono',monospace;color:#e8eaf0}"
            ".ph{background:#0d1322;border:1px dashed #1c2740;border-radius:20px;padding:32px 24px;text-align:center;margin-bottom:20px}"
            ".sec{font-size:10px;text-transform:uppercase;letter-spacing:.18em;color:#38e8c5;font-weight:700;margin-bottom:14px}"
            "</style></head><body>"
            "<div class='ph'>"
              "<div style='font-size:46px;opacity:.4'>🔮</div>"
              "<div style='font-family:Syne,sans-serif;font-size:17px;color:#6b7a99;margin-top:12px;line-height:1.6'>"
                "Enter patient parameters<br>"
                "<span style='color:#e63d6f;font-weight:700'>and hit Run Risk Prediction</span>"
              "</div>"
            "</div>"
            "<div class='sec'>📐 Class Means — Model Internals</div>"
            + m_html +
            "<div style='margin-top:12px;font-size:10px;color:#6b7a99'>"
              "<span style='color:#2adc88'>■</span> No Diabetes &nbsp;&nbsp;"
              "<span style='color:#e63d6f'>■</span> Diabetes"
            "</div>"
            "</body></html>"
        )
        components.html(ph_html, height=680, scrolling=False)
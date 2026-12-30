import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

# ============================================================
# UMK FYP2 DASHBOARD
# Data Quality Assessment Framework for FSN
# Values are taken from the two supplied Jupyter notebooks.
# ============================================================

st.set_page_config(
    page_title="UMK | FYP2 FSN Dashboard",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="expanded",
)

MAROON = "#790027"
DARK_MAROON = "#430016"
GOLD = "#E8B33B"
PALE_GOLD = "#FFF5DF"
PALE_PINK = "#F8E9EE"
INK = "#292329"
MUTED = "#746A70"

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&display=swap');
    html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; }}
    .stApp {{ background: #FBFAF8; color: {INK}; }}
    [data-testid="stSidebar"] {{
        background: linear-gradient(180deg, {DARK_MAROON} 0%, #720023 70%, #4A0019 100%);
    }}
    [data-testid="stSidebar"] * {{ color: #FFFFFF !important; }}
    [data-testid="stSidebar"] [data-testid="stMarkdownContainer"] p {{ font-weight: 600; }}
    .umk-brand {{
        padding: 10px 8px 18px 8px; border-bottom: 1px solid rgba(255,255,255,.35);
        margin-bottom: 18px;
    }}
    .umk-mark {{
        display:inline-flex; align-items:center; justify-content:center;
        width:42px;height:42px;border-radius:12px;background:#fff;color:{MAROON};
        font-weight:900;font-size:19px;margin-right:10px;
    }}
    .brand-name {{ font-size:23px;font-weight:800;letter-spacing:1px; }}
    .brand-sub {{ font-size:10px;letter-spacing:2px;opacity:.9; }}
    .hero {{
        background: linear-gradient(90deg, rgba(74,0,25,.98) 0%, rgba(120,0,38,.93) 58%, rgba(120,0,38,.10) 100%), url('assets/children_header.png') center right / cover no-repeat;
        border-radius: 18px; padding: 25px 30px; color: white; margin: 2px 0 18px 0;
        border-left: 7px solid {GOLD}; position: relative; overflow:hidden;
        min-height: 150px;
    }}
    .hero:after {{
        content:' '; position:absolute; right:-55px; top:-110px; width:300px;height:300px;
        border:22px solid rgba(232,179,59,.85); border-radius:50%;
        box-shadow:0 0 0 22px rgba(232,179,59,.10);
    }}
    .hero-kicker {{ color:{GOLD};font-size:15px;font-weight:800;letter-spacing:2px; }}
    .hero h1 {{ color:white;font-size:clamp(23px,3vw,36px);line-height:1.12;margin:7px 0; }}
    .hero p {{ color:#F9EAF0;margin:0;font-size:15px; }}
    .hero-note {{ position:relative;z-index:2;max-width:78%; }}
    .metric-card {{
        background: linear-gradient(135deg, #F9E9EE 0%, #FFFDFC 100%);
        border:1px solid #F0DDE4;border-radius:15px;padding:15px 17px;
        min-height:112px;box-shadow:0 2px 8px rgba(70,0,25,.04);
    }}
    .metric-card.gold {{ background:linear-gradient(135deg,#FFF4DB,#FFFCF5);border-color:#F1E4C7; }}
    .metric-label {{ color:{MUTED};font-size:13px;font-weight:700; }}
    .metric-value {{ color:{MAROON};font-size:29px;font-weight:800;line-height:1.25;margin-top:4px; }}
    .metric-help {{ color:{MUTED};font-size:12px; }}
    .section-card {{
        background:white;border:1px solid #E9E5E6;border-radius:16px;padding:17px 18px;
        box-shadow:0 2px 7px rgba(30,0,10,.035);margin-bottom:14px;
    }}
    .section-title {{font-size:19px;font-weight:800;color:#2B2025;margin-bottom:10px;}}
    .alg-card {{
        background:{PALE_PINK};border:1px solid #F0DCE3;border-radius:13px;padding:13px;
        min-height:116px;
    }}
    .alg-card.gold {{background:{PALE_GOLD};border-color:#F0E4C9;}}
    .alg-name {{font-size:15px;font-weight:800;color:{MAROON};}}
    .alg-desc {{font-size:12px;color:#4F464B;line-height:1.4;margin-top:5px;}}
    .small-note {{font-size:12px;color:{MUTED};}}
    .stTabs [data-baseweb="tab-list"] {{gap:8px;}}
    .stTabs [data-baseweb="tab"] {{background:#F5EDF0;border-radius:9px 9px 0 0;padding:9px 15px;}}
    .stTabs [aria-selected="true"] {{background:{MAROON};color:white;}}
    div[data-testid="stMetric"] {{background:#FFF;border:1px solid #EEE5E8;padding:12px;border-radius:12px;}}
    </style>
    """,
    unsafe_allow_html=True,
)

# ----- Sidebar -----
with st.sidebar:
    st.markdown(
        """
        <div class="umk-brand">
          <div><span class="umk-mark">UMK</span><span class="brand-name">UMK</span></div>
          <div class="brand-sub">UNIVERSITI MALAYSIA KELANTAN</div>
        </div>
        <div style="font-size:17px;font-weight:800;margin:8px 0 14px 4px;">FYP2 DASHBOARD</div>
        """,
        unsafe_allow_html=True,
    )
    page = st.radio(
        "Navigation",
        ["Overview", "Dataset Information", "Data Quality Assessment", "Algorithm Overview", "Model Performance"],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.caption("Final Year Project 2 · FSN")

# ----- Header -----
st.markdown(
    """
    <div class="hero">
      <div class="hero-note">
        <div class="hero-kicker">FYP2 · UNIVERSITI MALAYSIA KELANTAN</div>
        <h1>Data Quality Assessment Framework for<br>Food Security and Nutrition (FSN)</h1>
        <p>Using Clustering and Classification Algorithms</p>
      </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Data source notebook mapping:
# 2022 = notebook with 60,737 records
# 2023 = notebook with 61,377 records
dataset = pd.DataFrame({
    "Year": ["2022", "2023"],
    "Records": [60737, 61377],
    "Attributes": [21, 21],
    "Binary eligible records": [16800, 16361],
    "Binary study coverage (%)": [27.66, 26.66],
})

dq = pd.DataFrame([
    ["2022", "Completeness", 82.52, 74.70],
    ["2022", "Validity", 99.59, 100.00],
    ["2022", "Consistency", 100.00, 99.47],
    ["2022", "Uniqueness", 100.00, 100.00],
    ["2023", "Completeness", 82.27, 74.26],
    ["2023", "Validity", 99.60, 100.00],
    ["2023", "Consistency", 100.00, 99.47],
    ["2023", "Uniqueness", 100.00, 100.00],
], columns=["Year", "Dimension", "Before (%)", "After (%)"])

performance = pd.DataFrame([
    ["Accuracy", 72.917, 74.122],
    ["F1-Macro", 67.048, 68.142],
    ["Balanced Accuracy", 67.577, 68.31],
    ["Minority Recall", 55.663, 55.14],
    ["Majority Recall", 79.490, 81.475],
    ["ROC-AUC", 76.974, 77.17],
], columns=["Metric", "2022", "2023"])

if page == "Overview":
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        ("DATASET 2022", "60,737", "Records", False),
        ("DATASET 2023", "61,377", "Records", False),
        ("TOTAL ATTRIBUTES", "21", "Features per dataset", True),
        ("TARGET CLASSES", "2", "Normal & Malnutrition", True),
    ]
    for col, (label, value, help_text, gold) in zip([c1,c2,c3,c4], cards):
        with col:
            st.markdown(
                f'<div class="metric-card {"gold" if gold else ""}"><div class="metric-label">{label}</div>'
                f'<div class="metric-value">{value}</div><div class="metric-help">{help_text}</div></div>',
                unsafe_allow_html=True,
            )
    st.write("")
    left, right = st.columns([1.05, 1])
    with left:
        st.markdown('<div class="section-card"><div class="section-title">Data Quality Assessment</div>', unsafe_allow_html=True)
        dq_long = dq.melt(id_vars=["Year","Dimension"], value_vars=["Before (%)","After (%)"], var_name="Stage", value_name="Score")
        fig = px.bar(dq_long, x="Dimension", y="Score", color="Year", barmode="group",
                     facet_col="Stage", category_orders={"Dimension":["Completeness","Validity","Consistency","Uniqueness"]},
                     color_discrete_map={"2022":MAROON,"2023":GOLD}, range_y=[0,105])
        fig.update_layout(height=340, margin=dict(l=8,r=8,t=15,b=5), legend_title_text="", paper_bgcolor="white",plot_bgcolor="white")
        fig.update_xaxes(title="", tickfont_size=10)
        fig.update_yaxes(title="Score (%)", gridcolor="#EEE9EB")
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div>', unsafe_allow_html=True)
    with right:
        st.markdown('<div class="section-card"><div class="section-title">Algorithm Overview</div>', unsafe_allow_html=True)
        a1,a2=st.columns(2)
        algs=[
            ("DBSCAN","Potential noise detection; compared filtering with retaining all records.",False),
            ("Random Forest","Feature importance and selection of six input features.",True),
            ("K-Means","Tested candidate cluster-derived features in comparative experiments.",True),
            ("Neural Network","Final classifier for Normal vs Malnutrition.",False),
        ]
        for idx,(name,desc,gold) in enumerate(algs):
            with [a1,a2][idx%2]:
                st.markdown(f'<div class="alg-card {"gold" if gold else ""}"><div class="alg-name">{name}</div><div class="alg-desc">{desc}</div></div>',unsafe_allow_html=True)
                st.write("")
        st.markdown('<p class="small-note">Final evaluated sequence: Random Forest → Neural Network. DBSCAN and K-Means were examined in comparative experiments.</p>',unsafe_allow_html=True)
        st.markdown('</div>',unsafe_allow_html=True)
    st.markdown('<div class="section-card"><div class="section-title">Model Performance Comparison</div>', unsafe_allow_html=True)
    p_long=performance.melt(id_vars="Metric",var_name="Year",value_name="Score")
    fig=px.bar(p_long,x="Metric",y="Score",color="Year",barmode="group",
               color_discrete_map={"2022":MAROON,"2023":GOLD},range_y=[0,100],text_auto=".2f")
    fig.update_traces(texttemplate="%{y:.2f}%",textposition="outside",cliponaxis=False)
    fig.update_layout(height=370,margin=dict(l=10,r=10,t=25,b=10),legend_title_text="",paper_bgcolor="white",plot_bgcolor="white")
    fig.update_xaxes(title="",tickangle=0,tickfont_size=11)
    fig.update_yaxes(title="Score (%)",gridcolor="#EEE9EB")
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown('</div>',unsafe_allow_html=True)

elif page == "Dataset Information":
    st.subheader("Dataset Information")
    st.caption("The 2022 and 2023 child nutritional datasets are assessed independently.")
    st.dataframe(dataset, use_container_width=True, hide_index=True)
    st.markdown("#### Dataset attributes")
    attributes = [
        "cm_rec_id","UMUR (BULAN)","BANGSA","AGAMA","JANTINA","PENDAPATAN KELUARGA",
        "GAJI BAPA","GAJI IBU","GAJI PENJAGA","STATUS PEMAKANAN","NEGERI","DAERAH",
        "PARLIMEN","DUN","JENIS TASKA","TASKA_LOKASI","BERAT (KG)","TINGGI (CM)",
        "BMI","WEIGHT FOR AGE","HEIGHT FOR AGE"
    ]
    cols=st.columns(3)
    for i,a in enumerate(attributes):
        cols[i%3].markdown(f"- {a}")
    st.info("Target variable: STATUS PEMAKANAN. Binary classification includes Normal and Malnutrition; records with unavailable/error labels are not part of the binary modelling subset.")

elif page == "Data Quality Assessment":
    st.subheader("Data Quality Assessment")
    st.caption("Before-and-after assessment scores extracted from the supplied notebooks.")
    year=st.selectbox("Select dataset year",["Both years","2022","2023"])
    view=dq if year=="Both years" else dq[dq["Year"]==year]
    long=view.melt(id_vars=["Year","Dimension"],var_name="Stage",value_name="Score")
    fig=px.bar(long,x="Dimension",y="Score",color="Stage",barmode="group",facet_col="Year",
               color_discrete_map={"Before (%)":MAROON,"After (%)":GOLD},range_y=[0,105],text_auto=".2f")
    fig.update_layout(height=430,margin=dict(l=10,r=10,t=35,b=10),legend_title_text="",paper_bgcolor="white",plot_bgcolor="white")
    fig.update_yaxes(title="Score (%)",gridcolor="#EEE9EB")
    fig.update_xaxes(title="")
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("#### Assessment notes")
    st.markdown("""
    - **Completeness:** decreased after assessment because hidden missing or invalid values were exposed and standardized.
    - **Validity:** numeric screening reached 100% among observed values after invalid values were flagged and masked.
    - **Consistency:** 99.47% after assessment on evaluable rule-record pairs; coverage is limited by unavailable measurements.
    - **Uniqueness:** 100% full-row uniqueness in both datasets.
    - **Accuracy and timeliness:** not assessable because independent reference measurements and trusted timestamps were unavailable.
    """)
    summary=pd.DataFrame([
        ["2022","Missing cells before / after","223,009 / 322,749"],
        ["2022","Invalid numeric values before / after","381 / 0"],
        ["2022","Binary eligible records","16,800"],
        ["2023","Missing cells before / after","228,508 / 331,713"],
        ["2023","Invalid numeric values before / after","375 / 0"],
        ["2023","Binary eligible records","16,361"],
    ],columns=["Year","Measure","Notebook output"])
    st.markdown("#### Additional data quality indicators")
    st.dataframe(summary,use_container_width=True,hide_index=True)

elif page == "Algorithm Overview":
    st.subheader("Algorithm Overview")
    st.markdown("The notebooks compare multiple analytical components, while the final evaluated model uses Random Forest feature selection followed by a Neural Network classifier.")
    details=[
        ("DBSCAN","Unsupervised","Potential noise detection","The Retain All strategy was selected; DBSCAN noise was not automatically treated as a data-quality error."),
        ("Random Forest","Supervised","Feature importance and feature selection","Six features were selected, reducing the encoded input feature space by approximately 99.3%."),
        ("K-Means","Unsupervised","Candidate cluster-derived features","Clustering representations were tested in controlled comparisons; clustering was not used in the final evaluated configuration."),
        ("Neural Network","Supervised","Final binary classifier","Final evaluated classifier for Normal vs Malnutrition, using six Random Forest-selected features."),
    ]
    for name,kind,role,desc in details:
        with st.container(border=True):
            st.markdown(f"### {name}")
            st.caption(f"{kind} learning · {role}")
            st.write(desc)
    st.markdown("#### Final evaluated configuration")
    config=pd.DataFrame([
        ["Final model sequence","Random Forest → Neural Network"],
        ["DBSCAN filtering","Retain All"],
        ["Random Forest features","6"],
        ["K-Means","Without clustering"],
        ["Neural Network hidden layers","(128, 64, 32)"],
        ["Learning rate","0.001"],
        ["Activation","ReLU"],
        ["Regularization alpha","0.001"],
        ["Batch size","64"],
        ["Decision threshold","0.37"],
    ],columns=["Parameter","Selected configuration"])
    st.dataframe(config,use_container_width=True,hide_index=True)

elif page == "Model Performance":
    st.subheader("Model Performance")
    st.caption("Independent test-set results from the final evaluated model in each notebook.")
    p_long=performance.melt(id_vars="Metric",var_name="Year",value_name="Score")
    fig=px.bar(p_long,x="Metric",y="Score",color="Year",barmode="group",
               color_discrete_map={"2022":MAROON,"2023":GOLD},range_y=[0,100],text_auto=".2f")
    fig.update_traces(texttemplate="%{y:.2f}%",textposition="outside",cliponaxis=False)
    fig.update_layout(height=460,margin=dict(l=10,r=10,t=35,b=10),legend_title_text="",paper_bgcolor="white",plot_bgcolor="white")
    fig.update_yaxes(title="Score (%)",gridcolor="#EEE9EB")
    fig.update_xaxes(title="")
    st.plotly_chart(fig,use_container_width=True,config={"displayModeBar":False})
    st.markdown("#### Independent test results")
    display=performance.copy()
    display["2022"]=display["2022"].map(lambda x:f"{x:.3f}%")
    display["2023"]=display["2023"].map(lambda x:f"{x:.3f}%")
    st.dataframe(display,use_container_width=True,hide_index=True)
    st.warning("The 80% test-accuracy target was not achieved in either dataset. Validation-based comparative candidates are not presented as final test results.")

st.markdown("---")
st.markdown('<div style="text-align:center;color:#8B7D83;font-size:11px;">FYP2 · Data Quality Assessment Framework for Food Security and Nutrition · Universiti Malaysia Kelantan</div>',unsafe_allow_html=True)

"""Smart Campus Support & Student Experience Dashboard."""

from datetime import datetime
from zoneinfo import ZoneInfo

import pandas as pd
import plotly.express as px
import streamlit as st

from data_generator import SERVICES
from database import add_case, load_cases
from risk import add_risk_columns, score_experience_risk


st.set_page_config(page_title="Smart Campus Support", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
  :root {color-scheme:light;}
  .stApp,[data-testid="stAppViewContainer"] {background:#f7f9fc;color:#172033;}
  [data-testid="stHeader"] {background:rgba(247,249,252,.96);}
  [data-testid="stSidebar"] {background:#173b63;border-right:0;}
  [data-testid="stSidebar"] * {color:#f8fbff !important;}
  [data-testid="stSidebar"] button {border-color:rgba(255,255,255,.30) !important;}
  .block-container {padding-top:1.4rem;padding-bottom:2.5rem;max-width:1450px;}
  h1,h2,h3 {color:#172033;}
  p,label,.stCaption {color:#475569;}
  .hero {padding:1.4rem 1.6rem;border-radius:12px;color:#173b63;background:white;border:1px solid #d8e1eb;border-left:6px solid #208c87;margin-bottom:.7rem;}
  .hero h1 {color:#173b63;margin:.25rem 0 0;font-size:clamp(1.65rem,2.5vw,2.25rem);line-height:1.2;}
  .hero p {color:#526273;margin:.45rem 0 0;font-size:1rem;}
  .hero-kicker {color:#208c87;font-size:.78rem;font-weight:700;}
  .question-grid {display:grid;grid-template-columns:1fr 1fr;gap:.8rem;margin:.4rem 0 1rem;}
  .question-card {background:white;border:1px solid #dce3eb;padding:.9rem 1rem;border-radius:10px;color:#334155;}
  .question-card strong {display:block;color:#173b63;margin-bottom:.25rem;}
  .question-card.answer {border-left:5px solid #208c87;}
  .section-heading {margin:1.25rem 0 .7rem;}
  .section-heading h2 {font-size:1.3rem;margin:0;color:#172033;}
  .section-heading p {margin:.18rem 0 0;font-size:.9rem;color:#64748b;}
  div[data-testid="stMetric"] {background:white;padding:.85rem;border-radius:10px;border:1px solid #dce3eb;min-height:100px;}
  div[data-testid="stMetric"] label,div[data-testid="stMetric"] [data-testid="stMetricLabel"] * {color:#64748b !important;font-weight:700 !important;}
  div[data-testid="stMetric"] [data-testid="stMetricValue"] * {color:#172033 !important;}
  .mini-card {height:100%;background:white;border:1px solid #dce3eb;border-radius:10px;padding:.9rem;}
  .mini-card .icon {font-size:1.25rem;}
  .mini-card .label {font-size:.76rem;color:#64748b;font-weight:700;text-transform:uppercase;letter-spacing:.03em;}
  .mini-card .value {font-size:1.05rem;color:#172033;font-weight:700;margin-top:.25rem;}
  .mini-card .note {font-size:.8rem;color:#64748b;margin-top:.18rem;}
  .risk-card {background:white;border:1px solid #dce3eb;border-radius:10px;padding:1rem;}
  .risk-low {border-left:5px solid #22c55e;}
  .risk-medium {border-left:5px solid #f59e0b;}
  .risk-high {border-left:5px solid #ef4444;}
  .step-card {background:#eff6ff;border:1px solid #bfdbfe;border-radius:10px;padding:.9rem 1rem;color:#1e3a5f;margin-bottom:.6rem;}
  .step-number {display:inline-flex;align-items:center;justify-content:center;width:25px;height:25px;border-radius:50%;background:#2563eb;color:white;font-weight:700;margin-right:.45rem;}
  [data-testid="stSidebar"] [role="radiogroup"] {gap:.35rem;}
  [data-testid="stSidebar"] [role="radiogroup"] label {background:rgba(255,255,255,.06);border:1px solid rgba(255,255,255,.12);border-radius:9px;padding:.55rem .65rem;}
  [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:rgba(255,255,255,.17);border-color:rgba(255,255,255,.35);}
  [data-testid="stSidebar"] .stButton button {background:rgba(255,255,255,.12) !important;color:white !important;border:1px solid rgba(255,255,255,.3) !important;}
  [data-testid="stDataFrame"],[data-testid="stPlotlyChart"] {background:white;border-radius:10px;border:1px solid #dce3eb;overflow:hidden;}
  [data-testid="stForm"] {background:white;border:1px solid #dce3eb;border-radius:10px;padding:1rem;}
  [data-baseweb="input"]>div,[data-baseweb="select"]>div,textarea {background:white !important;color:#172033 !important;}
  input,textarea {color:#172033 !important;-webkit-text-fill-color:#172033 !important;}
  [data-testid="stExpander"] {background:white;border-radius:10px;border:1px solid #dce3eb;}
  .stAlert {border-radius:10px;}
  footer {visibility:hidden;}
  @media(max-width:900px){.question-grid{grid-template-columns:1fr}.hero{padding:1.2rem}.block-container{padding-left:1rem;padding-right:1rem;}}
</style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=3)
def get_data() -> pd.DataFrame:
    return add_risk_columns(load_cases())


def section_heading(icon: str, title: str, subtitle: str) -> None:
    st.markdown(f"<div class='section-heading'><h2>{icon} {title}</h2><p>{subtitle}</p></div>", unsafe_allow_html=True)


def table_for_display(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a table copy with clear text instead of read-only checkboxes."""
    display = frame.copy()
    if "reopened" in display.columns:
        display["reopened"] = display["reopened"].map({True: "Yes", False: "No"})
    return display


def polish_chart(figure, height: int = 390):
    """Give every Plotly chart the same clear light theme."""
    figure.update_layout(template="plotly_white", height=height, margin=dict(l=25,r=25,t=65,b=30), paper_bgcolor="#ffffff", plot_bgcolor="#ffffff", font=dict(color="#334155",family="Arial"), title_font=dict(color="#172033",size=17), legend_title_text="", hoverlabel=dict(bgcolor="white",font_color="#172033"))
    figure.update_xaxes(gridcolor="#edf2f7",zerolinecolor="#edf2f7")
    figure.update_yaxes(gridcolor="#edf2f7",zerolinecolor="#edf2f7")
    return figure


def filter_cases(frame: pd.DataFrame, key: str) -> pd.DataFrame:
    with st.expander("🔎 Search and filter cases", expanded=True):
        a,b,c = st.columns(3)
        services = a.multiselect("Campus service", sorted(frame.service.unique()), key=f"{key}_service")
        statuses = b.multiselect("Current status", sorted(frame.status.unique()), key=f"{key}_status")
        risks = c.multiselect("Experience risk", ["Low","Medium","High"], key=f"{key}_risk")
        search = st.text_input("Search by case ID, title, category or description", placeholder="Example: Wi-Fi, SCS-0042, hall ticket...", key=f"{key}_search")
    result = frame.copy()
    if services: result = result[result.service.isin(services)]
    if statuses: result = result[result.status.isin(statuses)]
    if risks: result = result[result.risk_level.isin(risks)]
    if search:
        combined = result[["case_id","title","category","description"]].fillna("").agg(" ".join,axis=1)
        result = result[combined.str.contains(search,case=False,regex=False)]
    return result


df = get_data()
resolved_mask = df.status.isin(["Resolved","Closed"])
poor_resolved = df[resolved_mask & ((df.satisfaction <= 2) | (df.risk_level == "High"))]

with st.sidebar:
    st.markdown("## 🎓 Campus Support")
    st.caption("MCA B Python Programming · CIA 3")
    st.markdown("---")
    st.markdown("### Navigate")
    page = st.radio(
        "Dashboard navigation",
        [
            "🏠 Overview",
            "🔎 Ticket Explorer",
            "🏢 Service Analytics",
            "💙 Experience Analytics",
            "➕ Raise New Case",
            "ℹ️ About the Project",
        ],
        label_visibility="collapsed",
    )
    st.markdown("---")
    st.markdown("### Dataset status")
    st.write(f"**{len(df):,}** cases loaded")
    st.write(f"**{df.service.nunique()}** campus services")
    refreshed_at = datetime.now(ZoneInfo("Asia/Kolkata")).strftime("%d %b %Y, %I:%M %p")
    st.write(f"Last refreshed **{refreshed_at}**")
    if st.button("↻ Refresh dashboard", width="stretch"):
        get_data.clear()
        st.rerun()
    st.markdown("---")
    st.markdown("### Risk legend")
    st.markdown("🟢 **Low:** 0–24 points")
    st.markdown("🟠 **Medium:** 25–49 points")
    st.markdown("🔴 **High:** 50–100 points")
    st.markdown("---")
    st.caption("Sample dataset · 400 cases")

st.markdown("""
<div class="hero">
  <div class="hero-kicker">MCA B Python Programming · CIA 3</div>
  <h1>Smart Campus Support &amp; Student Experience Dashboard</h1>
  <p>A campus support dashboard for examining delays, follow-ups and student feedback.</p>
</div>
<div class="question-grid">
  <div class="question-card"><strong>Core question</strong>Why can a student still have a poor experience after a ticket is marked resolved?</div>
  <div class="question-card answer"><strong>Main idea</strong>Ticket closure shows the outcome; experience signals show the effort behind it.</div>
</div>
""", unsafe_allow_html=True)

if "created_case" in st.session_state:
    st.success(f"✅ Case {st.session_state.pop('created_case')} was saved. All KPIs and charts now include it.")

if page == "🏠 Overview":
    section_heading(
        "📊",
        "Campus support at a glance",
        "Live summary of the current case dataset",
    )
    k1, k2, k3, k4, k5 = st.columns(5)
    k1.metric("Total cases", f"{len(df):,}", "Live dataset")
    k2.metric("Open / in progress", int((~resolved_mask).sum()), "Needs attention")
    k3.metric("Resolution rate", f"{resolved_mask.mean():.1%}", "Resolved + closed")
    k4.metric(
        "High experience risk",
        int((df.risk_level == "High").sum()),
        "Priority review",
    )
    k5.metric("Poor despite resolved", len(poor_resolved), "Hidden experience gap")

    busiest = df.service.value_counts().idxmax()
    slowest = df.groupby("service").resolution_hours.median().idxmax()
    highest_risk_service = df.groupby("service").risk_score.mean().idxmax()
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "🔥", "Busiest service", busiest, f"{int((df.service == busiest).sum())} cases"),
        (c2, "⏱️", "Slowest median resolution", slowest, f"{df[df.service == slowest].resolution_hours.median():.1f} hours"),
        (c3, "⚠️", "Highest average risk", highest_risk_service, f"{df[df.service == highest_risk_service].risk_score.mean():.1f} points"),
        (c4, "⭐", "Average satisfaction", f"{df.satisfaction.mean():.2f} / 5", "Rated resolved cases"),
    ]
    for col, icon, label, value, note in cards:
        col.markdown(
            f"<div class='mini-card'><div class='icon'>{icon}</div>"
            f"<div class='label'>{label}</div><div class='value'>{value}</div>"
            f"<div class='note'>{note}</div></div>",
            unsafe_allow_html=True,
        )

    section_heading("📈", "Trends and risk mix", "Hover over charts to inspect exact values")
    left, right = st.columns([1.35, 1])
    monthly = (
        df.assign(month=pd.to_datetime(df.created_at).dt.to_period("M").astype(str))
        .groupby(["month", "status"])
        .size()
        .reset_index(name="cases")
    )
    trend = px.area(
        monthly,
        x="month",
        y="cases",
        color="status",
        markers=True,
        title="Cases over time by current status",
        color_discrete_map={
            "Closed": "#0f766e",
            "Resolved": "#2563eb",
            "In Progress": "#f59e0b",
            "Open": "#ef4444",
        },
    )
    left.plotly_chart(polish_chart(trend), width="stretch")
    risk_counts = (
        df.risk_level.value_counts()
        .reindex(["Low", "Medium", "High"], fill_value=0)
        .reset_index()
    )
    donut = px.pie(
        risk_counts,
        names="risk_level",
        values="count",
        hole=0.63,
        title="Student experience risk distribution",
        color="risk_level",
        color_discrete_map={"Low": "#22c55e", "Medium": "#f59e0b", "High": "#ef4444"},
    )
    donut.update_traces(textposition="inside", textinfo="percent+label")
    right.plotly_chart(polish_chart(donut), width="stretch")

    p1, p2 = st.columns(2)
    priority_counts = (
        df.priority.value_counts()
        .reindex(["Low", "Medium", "High", "Critical"], fill_value=0)
        .reset_index()
    )
    priority_chart = px.bar(
        priority_counts,
        x="priority",
        y="count",
        color="priority",
        title="Case load by priority",
        color_discrete_map={
            "Low": "#60a5fa",
            "Medium": "#fbbf24",
            "High": "#fb7185",
            "Critical": "#b91c1c",
        },
    )
    priority_chart.update_layout(showlegend=False)
    p1.plotly_chart(polish_chart(priority_chart, 330), width="stretch")
    service_risk = df.groupby("service").risk_score.mean().sort_values().reset_index()
    risk_bar = px.bar(
        service_risk,
        x="risk_score",
        y="service",
        orientation="h",
        title="Average experience risk by service",
        color="risk_score",
        color_continuous_scale=["#bfdbfe", "#f59e0b", "#ef4444"],
    )
    risk_bar.update_coloraxes(showscale=False)
    p2.plotly_chart(polish_chart(risk_bar, 330), width="stretch")

    section_heading(
        "🚩",
        "Resolved, but still a poor experience",
        "Cases where operational closure hides student frustration",
    )
    poor_columns = [
        "case_id",
        "service",
        "status",
        "waiting_hours",
        "handoffs",
        "follow_ups",
        "reopened",
        "satisfaction",
        "risk_level",
        "risk_reasons",
    ]
    poor_display = table_for_display(poor_resolved[poor_columns].head(12))
    st.dataframe(
        poor_display,
        width="stretch",
        hide_index=True,
        column_config={
            "case_id": "Case ID",
            "waiting_hours": st.column_config.NumberColumn("Wait (h)", format="%.1f"),
            "reopened": "Reopened?",
            "satisfaction": st.column_config.NumberColumn("Rating", format="%d ⭐"),
            "risk_level": "Risk",
        },
    )

elif page == "🔎 Ticket Explorer":
    section_heading(
        "🔎",
        "Ticket Explorer",
        "Search, filter and understand individual campus support cases",
    )
    shown = filter_cases(df, "explorer")
    m1, m2, m3, m4 = st.columns(4)
    m1.metric("Matching cases", len(shown))
    m2.metric(
        "Unresolved",
        int((~shown.status.isin(["Resolved", "Closed"])).sum()),
    )
    m3.metric("High risk", int((shown.risk_level == "High").sum()))
    m4.metric("Reopened", int(shown.reopened.sum()))
    columns = [
        "case_id",
        "created_at",
        "service",
        "category",
        "priority",
        "status",
        "waiting_hours",
        "resolution_hours",
        "follow_ups",
        "handoffs",
        "reopened",
        "satisfaction",
        "risk_score",
        "risk_level",
    ]
    st.dataframe(
        table_for_display(shown[columns]),
        width="stretch",
        hide_index=True,
        column_config={
            "case_id": "Case ID",
            "created_at": "Created",
            "waiting_hours": st.column_config.NumberColumn("Wait (h)", format="%.1f"),
            "resolution_hours": st.column_config.NumberColumn("Resolution (h)", format="%.1f"),
            "reopened": "Reopened?",
            "risk_score": st.column_config.ProgressColumn(
                "Risk score", min_value=0, max_value=100, format="%d"
            ),
        },
    )
    options = shown.case_id.tolist()
    if options:
        section_heading(
            "🧭", "Explain one case", "Every risk level is supported by visible reasons"
        )
        selected = st.selectbox("Select a case ID", options)
        row = shown[shown.case_id == selected].iloc[0]
        score, level, reasons = score_experience_risk(row)
        st.markdown(
            f"<div class='risk-card risk-{level.lower()}'>"
            f"<b>{selected} · {row.title}</b><br>"
            f"<span style='font-size:1.35rem;font-weight:800;color:#172033'>"
            f"{level} risk — {score}/100</span><br>"
            f"<span style='color:#64748b'>{' • '.join(reasons)}</span></div>",
            unsafe_allow_html=True,
        )
    else:
        st.warning("No cases match those filters. Remove one or more filters to continue.")

elif page == "🏢 Service Analytics":
    section_heading(
        "🏢",
        "Service performance",
        "Compare demand, speed, satisfaction and experience risk across campus services",
    )
    by_service = (
        df.groupby("service")
        .agg(
            cases=("case_id", "count"),
            resolution_rate=(
                "status",
                lambda status: status.isin(["Resolved", "Closed"]).mean(),
            ),
            median_resolution_hours=("resolution_hours", "median"),
            average_satisfaction=("satisfaction", "mean"),
            average_risk=("risk_score", "mean"),
            high_risk_cases=("risk_level", lambda risk: (risk == "High").sum()),
        )
        .reset_index()
    )
    top = by_service.sort_values("cases", ascending=False).iloc[0]
    best = by_service.sort_values("average_satisfaction", ascending=False).iloc[0]
    fastest = by_service.sort_values("median_resolution_hours").iloc[0]

    s1, s2, s3 = st.columns(3)
    s1.metric("Highest demand", top.service, f"{int(top.cases)} cases")
    s2.metric("Highest satisfaction", best.service, f"{best.average_satisfaction:.2f} / 5")
    s3.metric(
        "Fastest median resolution",
        fastest.service,
        f"{fastest.median_resolution_hours:.1f} hours",
    )

    c1, c2 = st.columns(2)
    demand = px.bar(
        by_service.sort_values("cases"),
        x="cases",
        y="service",
        orientation="h",
        title="Demand by campus service",
        color="cases",
        color_continuous_scale=["#bfdbfe", "#2563eb"],
    )
    demand.update_coloraxes(showscale=False)
    c1.plotly_chart(polish_chart(demand), width="stretch")
    comparison = px.scatter(
        by_service,
        x="median_resolution_hours",
        y="average_satisfaction",
        size="cases",
        color="average_risk",
        hover_name="service",
        title="Speed, satisfaction and risk",
        color_continuous_scale=["#22c55e", "#f59e0b", "#ef4444"],
        labels={
            "median_resolution_hours": "Median resolution hours",
            "average_satisfaction": "Average satisfaction",
        },
    )
    c2.plotly_chart(polish_chart(comparison), width="stretch")
    st.dataframe(
        by_service.style.format(
            {
                "resolution_rate": "{:.1%}",
                "median_resolution_hours": "{:.1f}",
                "average_satisfaction": "{:.2f}",
                "average_risk": "{:.1f}",
            }
        ),
        width="stretch",
        hide_index=True,
    )

elif page == "💙 Experience Analytics":
    section_heading(
        "💙",
        "Student experience signals",
        "Measure the effort and friction hidden behind ticket status",
    )
    resolved = df[resolved_mask].copy()
    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Median waiting", f"{df.waiting_hours.median():.1f} h", "Before support starts")
    e2.metric("Cases with handoffs", f"{(df.handoffs > 0).mean():.1%}", "Moved between teams")
    e3.metric("Cases with follow-ups", f"{(df.follow_ups > 0).mean():.1%}", "Student chased progress")
    e4.metric("Reopened resolved cases", f"{resolved.reopened.mean():.1%}", "Issue returned")

    c1, c2 = st.columns(2)
    wait_risk = px.box(
        df,
        x="risk_level",
        y="waiting_hours",
        color="risk_level",
        category_orders={"risk_level": ["Low", "Medium", "High"]},
        log_y=True,
        title="Waiting time grows with experience risk",
        color_discrete_map={"Low": "#22c55e", "Medium": "#f59e0b", "High": "#ef4444"},
        labels={
            "risk_level": "Experience risk",
            "waiting_hours": "Waiting hours (log scale)",
        },
    )
    c1.plotly_chart(polish_chart(wait_risk), width="stretch")
    rated_resolved = resolved.dropna(subset=["satisfaction"])
    satisfaction = px.histogram(
        rated_resolved,
        x="satisfaction",
        color="reopened",
        barmode="group",
        nbins=5,
        title="Satisfaction: reopened vs not reopened",
        color_discrete_map={False: "#2563eb", True: "#ef4444"},
        labels={"satisfaction": "Satisfaction (1–5)", "count": "Cases"},
    )
    c2.plotly_chart(polish_chart(satisfaction), width="stretch")

    c3, c4 = st.columns(2)
    effort = df.assign(student_effort=df.follow_ups + df.handoffs)
    effort_chart = px.scatter(
        effort,
        x="student_effort",
        y="risk_score",
        color="risk_level",
        size="waiting_hours",
        hover_data=["case_id", "service", "status"],
        title="More effort usually means higher risk",
        color_discrete_map={"Low": "#22c55e", "Medium": "#f59e0b", "High": "#ef4444"},
        labels={"student_effort": "Handoffs + follow-ups", "risk_score": "Risk score"},
    )
    c3.plotly_chart(polish_chart(effort_chart, 360), width="stretch")
    friction = pd.DataFrame(
        {
            "Signal": ["Long wait (>24h)", "Any handoff", "Any follow-up", "Reopened"],
            "Cases": [
                (df.waiting_hours > 24).sum(),
                (df.handoffs > 0).sum(),
                (df.follow_ups > 0).sum(),
                df.reopened.sum(),
            ],
        }
    )
    friction_chart = px.bar(
        friction,
        x="Cases",
        y="Signal",
        orientation="h",
        title="Most common experience-friction signals",
        color="Cases",
        color_continuous_scale=["#bfdbfe", "#1d4ed8"],
    )
    friction_chart.update_coloraxes(showscale=False)
    c4.plotly_chart(polish_chart(friction_chart, 360), width="stretch")
    st.info("💡 Missing satisfaction adds no negative points. An unresolved case independently receives +25 because its outcome is still uncertain.")

elif page == "➕ Raise New Case":
    section_heading(
        "➕",
        "Raise a new campus support case",
        "Submit a demonstration case and watch the dashboard update immediately",
    )
    form_col, guide_col = st.columns([1.45, 0.75])
    with guide_col:
        st.markdown("### How it works")
        st.markdown("<div class='step-card'><span class='step-number'>1</span><b>Choose the service</b><br>Select the campus team that should handle the issue.</div>",unsafe_allow_html=True)
        st.markdown("<div class='step-card'><span class='step-number'>2</span><b>Describe the problem</b><br>Give a short, clear description without private information.</div>",unsafe_allow_html=True)
        st.markdown("<div class='step-card'><span class='step-number'>3</span><b>Live dashboard update</b><br>SQLite stores the case and all metrics refresh.</div>",unsafe_allow_html=True)
        st.warning("🔒 Do not enter names, student IDs, email addresses or phone numbers.")
    with form_col:
        service = st.selectbox(
            "Campus service *",
            list(SERVICES),
            help="Select the service responsible for the issue",
        )
        with st.form("new_case", clear_on_submit=True):
            category = st.selectbox("Issue category *", SERVICES[service])
            priority = st.select_slider(
                "Priority *",
                options=["Low", "Medium", "High", "Critical"],
                value="Medium",
            )
            title = st.text_input(
                "Short title *",
                max_chars=100,
                placeholder="Example: Wi-Fi disconnecting in computer lab",
            )
            description = st.text_area(
                "Describe the issue *",
                max_chars=600,
                height=150,
                placeholder="Explain what happened, where it happened and how it affected you...",
            )
            consent = st.checkbox("I confirm that I have not entered private student data")
            submitted = st.form_submit_button(
                "Submit support case →", type="primary", width="stretch"
            )
        if submitted:
            if not consent:
                st.error("Please confirm the privacy statement before submitting.")
            else:
                try:
                    new_id = add_case(
                        {
                            "service": service,
                            "category": category,
                            "priority": priority,
                            "title": title,
                            "description": description,
                        }
                    )
                    get_data.clear()
                    st.session_state["created_case"] = new_id
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))

elif page == "ℹ️ About the Project":
    section_heading(
        "ℹ️", "About the project", "A campus support dashboard built for MCA Python Programming CIA 3"
    )
    a1, a2, a3 = st.columns(3)
    a1.markdown(
        "<div class='mini-card'><div class='icon'>🎯</div>"
        "<div class='label'>Purpose</div><div class='value'>Look beyond closure</div>"
        "<div class='note'>Measure how well support was experienced, not only whether it ended.</div></div>",
        unsafe_allow_html=True,
    )
    a2.markdown(
        "<div class='mini-card'><div class='icon'>⚡</div>"
        "<div class='label'>Real-time meaning</div>"
        "<div class='value'>Live user-action updates</div>"
        "<div class='note'>Form submissions persist in SQLite and immediately refresh analysis.</div></div>",
        unsafe_allow_html=True,
    )
    a3.markdown(
        "<div class='mini-card'><div class='icon'>🛡️</div>"
        "<div class='label'>Dataset</div><div class='value'>400 sample cases</div>"
        "<div class='note'>Sample records for demonstrating the dashboard features.</div></div>",
        unsafe_allow_html=True,
    )
    st.markdown("### Experience-risk rule")
    r1, r2, r3 = st.columns(3)
    r1.success("🟢 **Low risk: 0–24**\n\nFew or no experience-friction signals")
    r2.warning("🟠 **Medium risk: 25–49**\n\nSome delay, effort or uncertainty")
    r3.error("🔴 **High risk: 50–100**\n\nMultiple serious experience problems")
    with st.expander("View the complete scoring rule", expanded=True):
        st.code(
            "Unresolved +25 | wait >8/+5, >24/+12, >48/+20 | resolution >24/+8, >72/+15\n"
            "Handoffs 1/+3, 2/+8, 3+/+15 | follow-ups 1/+4, 2/+9, 3+/+15\n"
            "Reopened +15 | satisfaction 3/+8, 1–2/+20 | Low <25, Medium 25–49, High 50+",
            language="text",
        )

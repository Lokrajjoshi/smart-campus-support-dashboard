"""Smart Campus Support & Student Experience Dashboard."""

import pandas as pd
import plotly.express as px
import streamlit as st

from data_generator import SERVICES
from database import add_case, load_cases, update_case_status
from risk import add_risk_columns, score_experience_risk


st.set_page_config(page_title="Smart Campus Support", page_icon="🎓", layout="wide", initial_sidebar_state="expanded")

st.markdown("""
<style>
  :root {color-scheme:light;--paper:#f4f1ea;--surface:#fffefa;--ink:#263238;--muted:#606966;--line:#d9d5cb;--nav:#263d46;--rust:#a95540;--sage:#7d9276;}
  .stApp,[data-testid="stAppViewContainer"] {background:var(--paper);color:var(--ink);}
  [data-testid="stHeader"] {background:rgba(244,241,234,.96);}
  [data-testid="stSidebar"] {background:var(--nav);border-right:1px solid #1b3038;}
  [data-testid="stSidebar"] * {color:#f7f4ec !important;}
  [data-testid="stSidebar"] button {border-color:rgba(255,255,255,.24) !important;}
  .block-container {padding-top:1.8rem;padding-bottom:3rem;max-width:1380px;}
  h1,h2,h3 {color:var(--ink);font-family:Georgia,"Times New Roman",serif;letter-spacing:-.02em;}
  p,label,.stCaption {color:#4e5b5a;}
  .brand {display:flex;align-items:center;gap:.75rem;padding:.5rem 0 1.3rem;border-bottom:1px solid rgba(255,255,255,.17);margin-bottom:1.25rem;}
  .brand-mark {display:flex;align-items:center;justify-content:center;width:42px;height:42px;background:#e6c17b;color:#263d46;font-family:Georgia,serif;font-size:1.15rem;font-weight:700;border-radius:4px;}
  .brand-name {font-size:1.02rem;font-weight:700;line-height:1.2;}.brand-sub {font-size:.76rem;color:#c5d0cb !important;margin-top:.2rem;}
  .nav-label {color:#c5d0cb !important;font-size:.7rem;font-weight:700;letter-spacing:.13em;text-transform:uppercase;margin:0 0 .55rem;}
  .hero {display:grid;grid-template-columns:minmax(0,1fr) 230px;align-items:end;gap:2rem;padding:1.4rem 0 1.5rem;border-top:4px solid var(--rust);border-bottom:1px solid var(--line);margin:0 0 1.5rem;}
  .hero-kicker {color:var(--rust);font-size:.72rem;font-weight:800;letter-spacing:.15em;text-transform:uppercase;}
  .hero h1 {color:var(--ink);font-size:clamp(2rem,3vw,3rem);line-height:1.04;margin:.55rem 0 .65rem;max-width:850px;}
  .hero p {color:#586462;margin:0;font-size:1rem;line-height:1.55;max-width:760px;}
  .hero-aside {border-left:1px solid var(--line);padding:.3rem 0 .3rem 1.2rem;}
  .hero-aside span {display:block;color:var(--rust);font-size:.68rem;font-weight:800;letter-spacing:.12em;text-transform:uppercase;margin-bottom:.45rem;}
  .hero-aside strong {display:block;color:#314a4d;font-family:Georgia,serif;font-size:1.05rem;line-height:1.35;}
  .section-heading {display:flex;align-items:flex-start;gap:.8rem;margin:1.6rem 0 .8rem;}
  .section-number {flex:0 0 34px;color:var(--rust);font-family:Georgia,serif;font-size:.9rem;font-weight:700;border-top:2px solid var(--rust);padding-top:.25rem;}
  .section-heading h2 {font-size:1.45rem;margin:0;color:var(--ink);}
  .section-heading p {margin:.2rem 0 0;font-size:.88rem;color:var(--muted);}
  div[data-testid="stMetric"] {background:var(--surface);padding:.95rem 1rem;border-radius:3px;border:1px solid var(--line);border-top:3px solid var(--sage);min-height:104px;}
  div[data-testid="stMetric"] label,div[data-testid="stMetric"] [data-testid="stMetricLabel"] * {color:#5f6865 !important;font-weight:700 !important;}
  div[data-testid="stMetric"] [data-testid="stMetricValue"] * {color:var(--ink) !important;font-family:Georgia,serif;}
  .mini-card {height:100%;background:var(--surface);border:1px solid var(--line);border-radius:3px;padding:1rem;border-top:3px solid var(--sage);}
  .mini-card .icon {font-family:Georgia,serif;font-size:.82rem;font-weight:700;color:var(--rust);letter-spacing:.08em;}
  .mini-card .label {font-size:.69rem;color:var(--muted);font-weight:800;text-transform:uppercase;letter-spacing:.09em;}
  .mini-card .value {font-size:1.02rem;color:var(--ink);font-weight:700;margin-top:.3rem;}
  .mini-card .note {font-size:.8rem;color:var(--muted);margin-top:.22rem;line-height:1.45;}
  .risk-card {background:var(--surface);border:1px solid var(--line);border-radius:3px;padding:1rem;}
  .risk-low {border-left:4px solid #6f9274;}.risk-medium {border-left:4px solid #c69244;}.risk-high {border-left:4px solid #b95545;}
  .step-card {background:#f0ece2;border-left:3px solid var(--sage);padding:.85rem 1rem;color:#374644;margin-bottom:.55rem;line-height:1.45;}
  .step-number {display:inline-flex;align-items:center;justify-content:center;width:23px;height:23px;background:var(--nav);color:white;font-family:Georgia,serif;font-weight:700;margin-right:.4rem;}
  [data-testid="stSidebar"] [role="radiogroup"] {gap:.28rem;}
  [data-testid="stSidebar"] [role="radiogroup"] label {background:transparent;border:0;border-left:3px solid transparent;border-radius:0;padding:.62rem .7rem;}
  [data-testid="stSidebar"] [role="radiogroup"] label:hover {background:rgba(255,255,255,.07);}
  [data-testid="stSidebar"] [role="radiogroup"] label:has(input:checked) {background:rgba(230,193,123,.16);border-left-color:#e6c17b;}
  [data-testid="stDataFrame"],[data-testid="stPlotlyChart"] {background:var(--surface);border-radius:3px;border:1px solid var(--line);overflow:hidden;}
  [data-testid="stForm"] {background:var(--surface);border:1px solid var(--line);border-radius:3px;padding:1.1rem;}
  [data-baseweb="input"]>div,[data-baseweb="select"]>div,textarea {background:var(--surface) !important;color:var(--ink) !important;}
  input,textarea {color:var(--ink) !important;-webkit-text-fill-color:var(--ink) !important;}
  [data-testid="stExpander"] {background:var(--surface);border-radius:3px;border:1px solid var(--line);}
  .stAlert {border-radius:3px;}
  [data-testid="stBaseButton-primary"] {background:#a95540;border-color:#a95540;color:#fffefa;}
  [data-testid="stBaseButton-primary"]:hover {background:#8f4434;border-color:#8f4434;color:#fffefa;}
  footer {visibility:hidden;}
  @media(max-width:900px){.hero{grid-template-columns:1fr;gap:1rem}.hero-aside{border-left:0;border-top:1px solid var(--line);padding:.75rem 0 0}.block-container{padding-left:1rem;padding-right:1rem;}}
</style>
""", unsafe_allow_html=True)


@st.cache_data(ttl=3)
def get_data() -> pd.DataFrame:
    frame = add_risk_columns(load_cases())
    created = pd.to_datetime(frame["created_at"])
    now = pd.Timestamp.now(tz="Asia/Kolkata").tz_localize(None)
    frame["age_hours"] = ((now - created).dt.total_seconds() / 3600).clip(lower=0)
    targets = {"Critical": 4, "High": 24, "Medium": 48, "Low": 72}
    frame["demo_target_hours"] = frame["priority"].map(targets)
    open_cases = ~frame["status"].isin(["Resolved", "Closed"])
    elapsed = frame["age_hours"].where(open_cases, frame["resolution_hours"].fillna(frame["age_hours"]))
    frame["demo_target_state"] = "Within demo target"
    frame.loc[elapsed > frame["demo_target_hours"], "demo_target_state"] = "Past demo target"
    return frame


def section_heading(icon: str, title: str, subtitle: str) -> None:
    section_numbers = {"📊": "01", "📈": "01", "🔎": "02", "🏢": "03", "💙": "04", "➕": "05", "ℹ️": "06", "🚩": "↳", "🧭": "↳"}
    number = section_numbers.get(icon, "•")
    st.markdown(f"<div class='section-heading'><span class='section-number'>{number}</span><div><h2>{title}</h2><p>{subtitle}</p></div></div>", unsafe_allow_html=True)


def table_for_display(frame: pd.DataFrame) -> pd.DataFrame:
    """Return a table copy with clear text instead of read-only checkboxes."""
    display = frame.copy()
    if "reopened" in display.columns:
        display["reopened"] = display["reopened"].map({True: "Yes", False: "No"})
    return display


def polish_chart(figure, height: int = 390):
    """Give every Plotly chart the same clear light theme."""
    figure.update_layout(template="plotly_white", height=height, margin=dict(l=25,r=25,t=65,b=30), paper_bgcolor="#fffefa", plot_bgcolor="#fffefa", font=dict(color="#4e5b5a",family="Arial"), title_font=dict(color="#263238",family="Georgia",size=17), legend_title_text="", hoverlabel=dict(bgcolor="#fffefa",font_color="#263238"))
    figure.update_xaxes(gridcolor="#e8e3d9",zerolinecolor="#d9d5cb")
    figure.update_yaxes(gridcolor="#e8e3d9",zerolinecolor="#d9d5cb")
    return figure


def filter_cases(frame: pd.DataFrame, key: str) -> pd.DataFrame:
    with st.expander("Search and filter cases", expanded=True):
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
    st.markdown("<div class='brand'><span class='brand-mark'>CS</span><div><div class='brand-name'>Campus Support</div><div class='brand-sub'>Service desk</div></div></div>", unsafe_allow_html=True)
    st.markdown("<div class='nav-label'>Pages</div>", unsafe_allow_html=True)
    page = st.radio(
        "Dashboard navigation",
        [
            "Overview",
            "Request Explorer",
            "Service Performance",
            "Experience Signals",
            "Raise a Request",
            "About",
        ],
        label_visibility="collapsed",
    )

st.markdown("""
<div class="hero">
  <div>
    <div class="hero-kicker">Campus service desk</div>
    <h1>Smart Campus Support<br>&amp; Student Experience</h1>
    <p>A shared place for students, faculty and staff to report campus service issues and see how support is going.</p>
  </div>
  <div class="hero-aside"><span>How it helps</span><strong>See the request.<br>Understand the experience.</strong></div>
</div>
""", unsafe_allow_html=True)

if "created_case" in st.session_state:
    st.success(f"Case {st.session_state.pop('created_case')} was saved. Dashboard figures now include it.")

if page == "Overview":
    section_heading(
        "📊",
        "Campus support at a glance",
        "Current requests, response outcomes and experience signals",
    )
    k1, k2, k3 = st.columns(3)
    k1.metric("Total requests", f"{len(df):,}", "Current records")
    k2.metric("Open / in progress", int((~resolved_mask).sum()), "Needs attention")
    k3.metric("Resolution rate", f"{resolved_mask.mean():.1%}", "Resolved + closed")
    k4, k5, k6 = st.columns(3)
    k4.metric(
        "High experience risk",
        int((df.risk_level == "High").sum()),
        "Priority review",
    )
    k5.metric("Poor despite resolved", len(poor_resolved), "Hidden experience gap")
    k6.metric(
        "Past demo target",
        int((df.demo_target_state.eq("Past demo target") & ~resolved_mask).sum()),
        "Open cases only",
    )
    st.caption("Illustrative project targets only; these are not official university service commitments.")

    overdue = df[df.demo_target_state.eq("Past demo target") & ~resolved_mask].copy()
    if not overdue.empty:
        section_heading("🚩", "Requests needing attention", "Open cases beyond the project’s illustrative service targets")
        overdue["age_hours"] = overdue["age_hours"].round(1)
        priority_order = {"Critical": 0, "High": 1, "Medium": 2, "Low": 3}
        overdue["priority_order"] = overdue["priority"].map(priority_order)
        st.dataframe(
            overdue.sort_values(["priority_order", "age_hours"], ascending=[True, False])
            [["case_id", "service", "priority", "status", "age_hours", "demo_target_hours", "risk_level"]]
            .head(8),
            width="stretch",
            hide_index=True,
            column_config={
                "age_hours": st.column_config.NumberColumn("Age (h)", format="%.1f"),
                "demo_target_hours": st.column_config.NumberColumn("Demo target (h)", format="%d"),
            },
        )

    busiest = df.service.value_counts().idxmax()
    slowest = df.groupby("service").resolution_hours.median().idxmax()
    highest_risk_service = df.groupby("service").risk_score.mean().idxmax()
    c1, c2, c3, c4 = st.columns(4)
    cards = [
        (c1, "01", "Busiest service", busiest, f"{int((df.service == busiest).sum())} cases"),
        (c2, "02", "Slowest median resolution", slowest, f"{df[df.service == slowest].resolution_hours.median():.1f} hours"),
        (c3, "03", "Highest average risk", highest_risk_service, f"{df[df.service == highest_risk_service].risk_score.mean():.1f} points"),
        (c4, "04", "Average satisfaction", f"{df.satisfaction.mean():.2f} / 5", "Rated resolved cases"),
    ]
    for col, icon, label, value, note in cards:
        col.markdown(
            f"<div class='mini-card'><div class='icon'>{icon} / QUICK INSIGHT</div>"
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
            "Closed": "#668674",
            "Resolved": "#627e9a",
            "In Progress": "#c69244",
            "Open": "#b95545",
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
        title="Support experience risk distribution",
        color="risk_level",
        color_discrete_map={"Low": "#6f9274", "Medium": "#c69244", "High": "#b95545"},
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
            "Low": "#7d9276",
            "Medium": "#c9a25e",
            "High": "#b9785e",
            "Critical": "#9b463b",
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
        color_continuous_scale=["#c9d7cc", "#c69244", "#b95545"],
    )
    risk_bar.update_coloraxes(showscale=False)
    p2.plotly_chart(polish_chart(risk_bar, 330), width="stretch")

    section_heading(
        "🚩",
        "Resolved requests with experience friction",
        "Cases where closure may hide extra effort or frustration",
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

elif page == "Request Explorer":
    section_heading(
        "🔎",
        "Request Explorer",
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
            f"<span style='font-size:1.35rem;font-weight:800;color:#263238'>"
            f"{level} risk — {score}/100</span><br>"
            f"<span style='color:#5f6865'>{' • '.join(reasons)}</span></div>",
            unsafe_allow_html=True,
        )
    else:
        st.warning("No cases match those filters. Remove one or more filters to continue.")

    section_heading("↳", "Track a request", "Look up the current status using the case ID shown after submission")
    with st.form("track_case"):
        lookup_id = st.text_input("Case ID", placeholder="Example: SCS-0401", max_chars=12).strip().upper()
        track_clicked = st.form_submit_button("Check request status")
    if track_clicked:
        tracked = df[df.case_id.eq(lookup_id)]
        if tracked.empty:
            st.error("That case ID was not found. Check the ID and try again.")
        else:
            case = tracked.iloc[0]
            st.info(
                f"**{case.case_id} · {case.title}**  \n"
                f"Service: {case.service} → {case.department}  ·  "
                f"Status: **{case.status}**  ·  Priority: **{case.priority}**"
            )
            if case.get("resolution_note", ""):
                st.caption(f"Resolution update: {case.resolution_note}")

    section_heading("↳", "Demonstration service desk", "Process requests submitted in this app")
    st.warning(
        "Demo controls have no staff sign-in. Use only synthetic examples; do not treat this public prototype as an official service desk."
    )
    submitted_cases = df[df.source.eq("User submitted in app")].copy()
    if submitted_cases.empty:
        st.caption("No new requests have been submitted in this session/database yet.")
    else:
        submitted_cases["age_hours"] = submitted_cases["age_hours"].round(1)
        st.dataframe(
            submitted_cases.sort_values("created_at", ascending=False)
            [["case_id", "service", "category", "priority", "status", "age_hours", "risk_level"]],
            width="stretch",
            hide_index=True,
            column_config={"age_hours": st.column_config.NumberColumn("Age (h)", format="%.1f")},
        )
        selected_case_id = st.selectbox("Select submitted case", submitted_cases.case_id.tolist())
        selected_case = submitted_cases[submitted_cases.case_id.eq(selected_case_id)].iloc[0]
        transitions = {
            "Open": ["In Progress"],
            "In Progress": ["Resolved"],
            "Resolved": ["In Progress", "Closed"],
            "Closed": [],
        }
        next_states = transitions[selected_case.status]
        if next_states:
            with st.form("update_case_status"):
                next_status = st.selectbox("Update status", next_states)
                resolution_note = st.text_area(
                    "Resolution note (required when resolving)", max_chars=600,
                    placeholder="Briefly describe what was done. Do not include personal data.",
                )
                update_clicked = st.form_submit_button("Save status update", type="primary")
            if update_clicked:
                try:
                    update_case_status(selected_case_id, next_status, resolution_note)
                    get_data.clear()
                    st.success(f"{selected_case_id} updated to {next_status}.")
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))
        else:
            st.caption("This case is closed. No further status changes are available in the demo workflow.")

elif page == "Service Performance":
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
        color_continuous_scale=["#c9d7cc", "#526f69"],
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
        color_continuous_scale=["#6f9274", "#c69244", "#b95545"],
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

elif page == "Experience Signals":
    section_heading(
        "💙",
        "Campus community experience signals",
        "Measure the effort and friction hidden behind request status",
    )
    resolved = df[resolved_mask].copy()
    e1, e2, e3, e4 = st.columns(4)
    e1.metric("Median waiting", f"{df.waiting_hours.median():.1f} h", "Before support starts")
    e2.metric("Cases with handoffs", f"{(df.handoffs > 0).mean():.1%}", "Moved between teams")
    e3.metric("Cases with follow-ups", f"{(df.follow_ups > 0).mean():.1%}", "Requester followed up")
    e4.metric("Reopened resolved cases", f"{resolved.reopened.mean():.1%}", "Issue returned")

    c1, c2 = st.columns(2)
    wait_risk = px.box(
        df,
        x="risk_level",
        y="waiting_hours",
        color="risk_level",
        category_orders={"risk_level": ["Low", "Medium", "High"]},
        log_y=True,
        title="Waiting time by support experience risk",
        color_discrete_map={"Low": "#6f9274", "Medium": "#c69244", "High": "#b95545"},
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
        title="Requester satisfaction: reopened vs not reopened",
        color_discrete_map={False: "#627e9a", True: "#b95545"},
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
        title="More follow-up effort can mean higher risk",
        color_discrete_map={"Low": "#6f9274", "Medium": "#c69244", "High": "#b95545"},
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
        color_continuous_scale=["#c9d7cc", "#526f69"],
    )
    friction_chart.update_coloraxes(showscale=False)
    c4.plotly_chart(polish_chart(friction_chart, 360), width="stretch")
    st.info("Missing satisfaction adds no negative points. An unresolved case independently receives +25 because its outcome is still uncertain.")

elif page == "Raise a Request":
    section_heading(
        "➕",
        "Raise a new campus support case",
        "For students, faculty, staff and other campus members. Submit a service issue and see it appear in the dashboard.",
    )
    form_col, guide_col = st.columns([1.45, 0.75])
    with guide_col:
        st.markdown("### How it works")
        st.markdown("<div class='step-card'><span class='step-number'>1</span><b>Choose the service</b><br>Select the campus team that should handle the issue.</div>",unsafe_allow_html=True)
        st.markdown("<div class='step-card'><span class='step-number'>2</span><b>Describe the problem</b><br>Give a short, clear description without private information.</div>",unsafe_allow_html=True)
        st.markdown("<div class='step-card'><span class='step-number'>3</span><b>Immediate update</b><br>Your new request appears in dashboard metrics.</div>",unsafe_allow_html=True)
        st.warning("For privacy, do not enter names, student IDs, email addresses or phone numbers.")
    with form_col:
        service = st.selectbox(
            "Campus service *",
            list(SERVICES),
            help="Select the service responsible for the issue",
        )
        form_version = st.session_state.get("case_form_version", 0)
        with st.form(f"new_case_{form_version}", clear_on_submit=False):
            category = st.selectbox(
                "Issue category *", SERVICES[service], key=f"case_category_{form_version}"
            )
            priority = st.select_slider(
                "Priority *",
                options=["Low", "Medium", "High", "Critical"],
                value="Medium",
                key=f"case_priority_{form_version}",
            )
            title = st.text_input(
                "Short title *",
                max_chars=100,
                placeholder="Example: Wi-Fi disconnecting in computer lab",
                key=f"case_title_{form_version}",
            )
            description = st.text_area(
                "Describe the issue *",
                max_chars=600,
                height=150,
                placeholder="Explain what happened, where it happened and how it affected you...",
                key=f"case_description_{form_version}",
            )
            consent = st.checkbox(
                "I confirm that I have not entered private student data (required)",
                value=False,
                key=f"privacy_confirmation_{form_version}",
            )
            submitted = st.form_submit_button(
                "Submit support case →", type="primary", width="stretch"
            )
        if submitted:
            if not consent:
                st.error("Tick the required privacy confirmation before submitting.")
            elif not title.strip() or not description.strip():
                st.error("Enter a short title and describe the issue before submitting.")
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
                    st.session_state["case_form_version"] = form_version + 1
                    st.rerun()
                except ValueError as error:
                    st.error(str(error))

elif page == "About":
    section_heading(
        "ℹ️", "About the project", "How the dashboard examines support outcomes and student experience"
    )
    a1, a2, a3 = st.columns(3)
    a1.markdown(
        "<div class='mini-card'><div class='icon'>01 / PURPOSE</div>"
        "<div class='label'>Purpose</div><div class='value'>Support for the campus community</div>"
        "<div class='note'>Students, faculty and staff can report campus service issues in one place.</div></div>",
        unsafe_allow_html=True,
    )
    a2.markdown(
        "<div class='mini-card'><div class='icon'>02 / UPDATES</div>"
        "<div class='label'>Immediate updates</div>"
        "<div class='value'>Requests appear as they are submitted</div>"
        "<div class='note'>The request is saved in SQLite and included in the refreshed analysis.</div></div>",
        unsafe_allow_html=True,
    )
    a3.markdown(
        "<div class='mini-card'><div class='icon'>03 / RECORDS</div>"
        "<div class='label'>Starting records</div><div class='value'>400 example requests</div>"
        "<div class='note'>Built-in records are examples; this app is not connected to live university systems.</div></div>",
        unsafe_allow_html=True,
    )
    st.markdown("### Experience-risk rule")
    r1, r2, r3 = st.columns(3)
    r1.success("**Low risk: 0–24**\n\nFew or no experience-friction signals")
    r2.warning("**Medium risk: 25–49**\n\nSome delay, effort or uncertainty")
    r3.error("**High risk: 50–100**\n\nMultiple serious experience problems")
    with st.expander("View the complete scoring rule", expanded=True):
        st.code(
            "Unresolved +25 | wait >8/+5, >24/+12, >48/+20 | resolution >24/+8, >72/+15\n"
            "Handoffs 1/+3, 2/+8, 3+/+15 | follow-ups 1/+4, 2/+9, 3+/+15\n"
            "Reopened +15 | satisfaction 3/+8, 1–2/+20 | Low <25, Medium 25–49, High 50+",
            language="text",
        )

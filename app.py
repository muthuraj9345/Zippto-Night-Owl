
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path
from src.ai_chatbot import ask_ai

# =====================================
# 1. PROJECT PATHS
# =====================================

BASE_DIR = Path(__file__).resolve().parent
DATA_DIR = BASE_DIR / "data"
REPORT_DIR = BASE_DIR / "reports"

# =====================================
# 2. PAGE CONFIGURATION
# =====================================

st.set_page_config(
    page_title="Zippto Night Owl",
    page_icon="🌙",
    layout="wide"
)


# =====================================
# 2A. ZIPPTO NIGHT OWL - DELIVERY APP THEME
# =====================================

st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Outfit:wght@500;600;700;800&display=swap');

:root {
    --ink: #f7f8ff;
    --muted: #aab6cc;
    --panel: #151d35;
    --line: rgba(255,255,255,.10);
}
.stApp {
    background:
      radial-gradient(ellipse at 8% 0%, rgba(255,112,67,.17), transparent 27%),
      radial-gradient(ellipse at 92% 8%, rgba(125,90,255,.20), transparent 30%),
      linear-gradient(135deg,#080d1c 0%,#10172c 52%,#11152b 100%);
    color:var(--ink);
    font-family:'DM Sans',sans-serif;
}
[data-testid="stHeader"] {background:rgba(8,13,28,.55);}
[data-testid="stSidebar"] {
    background:linear-gradient(180deg,#151d38 0%,#10172c 100%);
    border-right:1px solid var(--line);
}
[data-testid="stSidebar"] h1,[data-testid="stSidebar"] h2,[data-testid="stSidebar"] h3 {color:#fff!important;}
.block-container {max-width:1580px;padding-top:1.5rem;padding-bottom:3rem;}
h1,h2,h3 {font-family:'Outfit',sans-serif!important;color:#fff!important;letter-spacing:-.025em;}
p,label,[data-testid="stCaptionContainer"] {color:var(--muted);}
[data-testid="stMetric"] {
    background:linear-gradient(145deg,rgba(37,49,82,.96),rgba(22,30,53,.96));
    border:1px solid rgba(255,255,255,.12);border-radius:19px;
    padding:18px 20px;box-shadow:0 12px 32px rgba(0,0,0,.20);
    min-height:116px;
}
[data-testid="stHorizontalBlock"] [data-testid="stMetric"]:nth-child(1) {border-top:3px solid #ff8a4c;}
[data-testid="stHorizontalBlock"] [data-testid="stMetric"]:nth-child(2) {border-top:3px solid #42d6c5;}
[data-testid="stHorizontalBlock"] [data-testid="stMetric"]:nth-child(3) {border-top:3px solid #9b8cff;}
[data-testid="stHorizontalBlock"] [data-testid="stMetric"]:nth-child(4) {border-top:3px solid #ffd166;}
[data-testid="stMetricLabel"] {color:#c0cbe0!important;font-weight:600;}
[data-testid="stMetricValue"] {color:#fff!important;font-family:'Outfit',sans-serif;font-weight:800;}
[data-testid="stMetricDelta"] {color:#63e6be!important;}
[data-testid="stPlotlyChart"],[data-testid="stDataFrame"],[data-testid="stTable"] {
    background:rgba(22,30,53,.78);border:1px solid var(--line);
    border-radius:17px;padding:8px;
}
div[data-testid="stExpander"] {background:rgba(22,30,53,.78);border:1px solid var(--line);border-radius:14px;}
.stButton>button,.stDownloadButton>button {
    background:linear-gradient(100deg,#ff7043,#ffb547);color:#171326;border:0;
    border-radius:12px;padding:.62rem 1.1rem;font-weight:800;transition:.2s;
}
.stButton>button:hover,.stDownloadButton>button:hover {
    background:linear-gradient(100deg,#ff925f,#ffd166);color:#171326;transform:translateY(-2px);
}
[data-testid="stTextInput"] input,[data-testid="stSelectbox"] div[data-baseweb="select"],
[data-testid="stDateInput"] input {background:#202b49;color:#fff;border-color:#3a4769;border-radius:10px;}
hr {border-color:var(--line);}
.zippto-hero {
  position:relative;overflow:hidden;display:flex;align-items:center;justify-content:space-between;
  gap:24px;padding:30px 34px;margin:0 0 26px;border-radius:25px;
  background:linear-gradient(112deg,#24264b 0%,#32245b 48%,#743c54 100%);
  border:1px solid rgba(255,255,255,.16);box-shadow:0 20px 55px rgba(0,0,0,.28);
}
.zippto-hero:before {content:"";position:absolute;width:330px;height:330px;border-radius:50%;right:8%;top:-210px;background:rgba(255,190,92,.18);}
.zippto-copy {position:relative;z-index:2;max-width:650px;}
.zippto-tag {color:#ffd166;text-transform:uppercase;letter-spacing:.19em;font-size:.72rem;font-weight:800;}
.zippto-title {font-family:'Outfit',sans-serif;color:#fff;font-size:clamp(2rem,4vw,3.25rem);font-weight:800;line-height:1.04;margin:10px 0;}
.zippto-sub {color:#e1def3;font-size:1rem;max-width:560px;}
.zippto-art {position:relative;z-index:1;width:300px;min-width:210px;filter:drop-shadow(0 14px 18px rgba(0,0,0,.28));}
.zippto-chip {display:inline-block;margin-top:16px;padding:7px 12px;border-radius:30px;background:rgba(255,255,255,.13);color:#fff;font-size:.78rem;font-weight:700;}
@media(max-width:700px){.zippto-hero{padding:22px;}.zippto-art{width:150px;min-width:120px;}.zippto-sub{font-size:.88rem;}}
</style>
""", unsafe_allow_html=True)

px.defaults.template = "plotly_dark"
px.defaults.color_discrete_sequence = [
    "#ff7043", "#35d0ba", "#a78bfa", "#ffd166",
    "#60a5fa", "#f472b6", "#a3e635", "#22d3ee"
]

st.markdown("""
<div class="zippto-hero">
  <div class="zippto-copy">
    <div class="zippto-tag">⚡ 10-minute delivery • Night operations</div>
    <div class="zippto-title">🌙 Zippto Night Owl</div>
    <div class="zippto-sub">Your midnight delivery command centre. Explore orders, customer demand,
    delivery performance and business profitability across cities.</div>
    <div class="zippto-chip">LIVE BUSINESS INTELLIGENCE EXPERIENCE</div>
  </div>
  <div class="zippto-art">
    <svg viewBox="0 0 360 230" xmlns="http://www.w3.org/2000/svg" role="img" aria-label="Delivery rider on scooter">
      <circle cx="270" cy="48" r="30" fill="#ffd166" opacity=".95"/>
      <path d="M270 8v-8M310 48h18M298 20l13-13M240 20l-13-13" stroke="#ffd166" stroke-width="4" stroke-linecap="round"/>
      <path d="M18 184h324" stroke="#d8d5ed" stroke-width="5" stroke-linecap="round" opacity=".55"/>
      <circle cx="95" cy="181" r="28" fill="#171a32" stroke="#e9e7f5" stroke-width="7"/>
      <circle cx="95" cy="181" r="9" fill="#ff9b54"/>
      <circle cx="270" cy="181" r="28" fill="#171a32" stroke="#e9e7f5" stroke-width="7"/>
      <circle cx="270" cy="181" r="9" fill="#ff9b54"/>
      <path d="M95 181l38-48 42 48h-80l25-31h94l56 31" fill="none" stroke="#ff9b54" stroke-width="10" stroke-linecap="round" stroke-linejoin="round"/>
      <path d="M165 135l30-37 38 3 27 34-31 15h-65z" fill="#ff7043"/>
      <path d="M184 99l-9-33 33-13 30 23-6 28z" fill="#f5a36c"/>
      <path d="M174 66q18-35 50-13l13 22-51 7z" fill="#28264e" stroke="#ffd166" stroke-width="5"/>
      <path d="M202 102l-30 34 39 15 26-27" fill="none" stroke="#f4c7a1" stroke-width="13" stroke-linecap="round"/>
      <path d="M218 145l-22 30M245 145l25 30" stroke="#e7e9f6" stroke-width="12" stroke-linecap="round"/>
      <rect x="235" y="83" width="58" height="49" rx="9" fill="#35d0ba" stroke="#fff" stroke-width="3"/>
      <path d="M247 83v-8q0-12 17-12t17 12v8" fill="none" stroke="#fff" stroke-width="5"/>
      <text x="264" y="112" font-size="14" font-weight="800" text-anchor="middle" fill="#10213a">ZIP</text>
      <path d="M30 122l13-13 13 13M15 145h40" stroke="#ffd166" stroke-width="5" stroke-linecap="round" fill="none"/>
      <path d="M310 145l12-12 12 12" stroke="#35d0ba" stroke-width="5" stroke-linecap="round" fill="none"/>
    </svg>
  </div>
</div>
""", unsafe_allow_html=True)

# =====================================
# 3. LOAD DATA
# =====================================

@st.cache_data
def load_data():

    orders = pd.read_csv(
        DATA_DIR / "cleaned_transactions.csv"
    )

    delivered = pd.read_csv(
        DATA_DIR / "cleaned_delivered_orders.csv"
    )

    orders["created_at_ist"] = pd.to_datetime(
        orders["created_at_ist"],
        errors="coerce"
    )

    delivered["created_at_ist"] = pd.to_datetime(
        delivered["created_at_ist"],
        errors="coerce"
    )

    delivered["delivered_minutes"] = pd.to_numeric(
        delivered["delivered_minutes"],
        errors="coerce"
    )

    delivered["promised_minutes"] = pd.to_numeric(
        delivered["promised_minutes"],
        errors="coerce"
    )

    orders["gmv"] = pd.to_numeric(
        orders["gmv"],
        errors="coerce"
    )

    return orders, delivered


try:
    orders, delivered = load_data()

except Exception as e:
    st.error(f"Data loading error: {e}")
    st.stop()


# =====================================
# 4. SIDEBAR FILTERS
# =====================================

st.sidebar.header("Dashboard Filters")

if "city" in orders.columns:

    cities = ["All"] + sorted(
        orders["city"].dropna().unique().tolist()
    )

    selected_city = st.sidebar.selectbox(
        "Select City",
        cities
    )

else:
    selected_city = "All"


valid_dates = orders["created_at_ist"].dropna()

if valid_dates.empty:
    st.error("No valid order dates available.")
    st.stop()

min_date = valid_dates.min().date()
max_date = valid_dates.max().date()

date_range = st.sidebar.date_input(
    "Select Date Range",
    value=(min_date, max_date),
    min_value=min_date,
    max_value=max_date
)

if isinstance(date_range, (tuple, list)) and len(date_range) == 2:

    start_date, end_date = date_range

else:
    start_date = min_date
    end_date = max_date


# =====================================
# 5. FILTER DATA
# =====================================

filtered_orders = orders.copy()
filtered_delivered = delivered.copy()

if selected_city != "All":

    filtered_orders = filtered_orders[
        filtered_orders["city"] == selected_city
    ]

    filtered_delivered = filtered_delivered[
        filtered_delivered["city"] == selected_city
    ]


filtered_orders = filtered_orders[
    (filtered_orders["created_at_ist"].dt.date >= start_date) &
    (filtered_orders["created_at_ist"].dt.date <= end_date)
]

filtered_delivered = filtered_delivered[
    (filtered_delivered["created_at_ist"].dt.date >= start_date) &
    (filtered_delivered["created_at_ist"].dt.date <= end_date)
]


# =====================================
# 6. DELIVERY STATUS
# =====================================

valid_delivery = filtered_delivered.dropna(
    subset=[
        "created_at_ist",
        "delivered_minutes",
        "promised_minutes"
    ]
).copy()

valid_delivery["is_delayed"] = (
    valid_delivery["delivered_minutes"] >
    valid_delivery["promised_minutes"]
)

valid_delivery["order_hour"] = (
    valid_delivery["created_at_ist"].dt.hour
)


# =====================================
# 7. BUSINESS OVERVIEW
# =====================================

st.header("📊 Business Overview")

total_orders = len(filtered_orders)
delivered_orders = len(filtered_delivered)

total_gmv = filtered_orders["gmv"].sum()

delayed_orders = int(
    valid_delivery["is_delayed"].sum()
)

delay_percentage = (
    delayed_orders / len(valid_delivery) * 100
    if len(valid_delivery) > 0 else 0
)

col1, col2, col3, col4 = st.columns(4)

col1.metric("Total Orders", f"{total_orders:,}")
col2.metric("Delivered Orders", f"{delivered_orders:,}")
col3.metric("Total GMV", f"₹{total_gmv:,.2f}")
col4.metric("Delay Percentage", f"{delay_percentage:.2f}%")


# =====================================
# 8. CITY-WISE ORDERS
# =====================================

st.header("🏙️ City-wise Order Analysis")

if "city" in filtered_orders.columns:

    city_orders = (
        filtered_orders.groupby("city")
        .size()
        .reset_index(name="total_orders")
        .sort_values("total_orders", ascending=False)
    )

    fig = px.bar(
        city_orders,
        x="city",
        y="total_orders",
        title="City-wise Total Orders",
        text_auto=True
    )

    fig.update_traces(marker_color="#ff7043")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 9. CITY-WISE GMV
# =====================================

if "city" in filtered_orders.columns:

    city_gmv = (
        filtered_orders.groupby("city")["gmv"]
        .sum()
        .reset_index()
        .sort_values("gmv", ascending=False)
    )

    fig = px.bar(
        city_gmv,
        x="city",
        y="gmv",
        title="City-wise GMV",
        text_auto=True
    )

    fig.update_traces(marker_color="#35d0ba")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 10. CITY-WISE DELIVERY DELAY
# =====================================

st.header("⏱️ City-wise Delivery Delay")

if "city" in valid_delivery.columns and not valid_delivery.empty:

    city_delay = (
        valid_delivery.groupby("city")
        .agg(
            total_orders=("is_delayed", "size"),
            delayed_orders=("is_delayed", "sum")
        )
        .reset_index()
    )

    city_delay["delay_percentage"] = (
        city_delay["delayed_orders"] /
        city_delay["total_orders"] * 100
    )

    fig = px.bar(
        city_delay,
        x="city",
        y="delay_percentage",
        title="City-wise Delay Percentage",
        text_auto=".2f"
    )

    fig.update_traces(marker_color="#a78bfa")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 11. TOP 10 STORES
# =====================================

st.header("🏪 Top 10 Stores")

store_summary = pd.DataFrame()

if "store_id" in valid_delivery.columns:

    store_summary = (
        valid_delivery.groupby("store_id")
        .agg(
            total_orders=("is_delayed", "size"),
            delayed_orders=("is_delayed", "sum")
        )
        .reset_index()
    )

    store_summary["delay_percentage"] = (
        store_summary["delayed_orders"] /
        store_summary["total_orders"] * 100
    )

    top_stores = store_summary.sort_values(
        "total_orders",
        ascending=False
    ).head(10)

    fig = px.bar(
        top_stores,
        x="store_id",
        y="total_orders",
        title="Top 10 Stores by Order Volume"
    )

    fig.update_traces(marker_color="#ffd166")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 12. TOP 10 RIDERS
# =====================================

st.header("🛵 Top 10 Riders")

rider_summary = pd.DataFrame()

if "rider_id" in valid_delivery.columns:

    rider_summary = (
        valid_delivery.groupby("rider_id")
        .agg(
            total_orders=("is_delayed", "size"),
            delayed_orders=("is_delayed", "sum")
        )
        .reset_index()
    )

    rider_summary["delay_percentage"] = (
        rider_summary["delayed_orders"] /
        rider_summary["total_orders"] * 100
    )

    top_riders = rider_summary.sort_values(
        "total_orders",
        ascending=False
    ).head(10)

    fig = px.bar(
        top_riders,
        x="rider_id",
        y="total_orders",
        title="Top 10 Riders by Order Volume"
    )

    fig.update_traces(marker_color="#60a5fa")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 13. DELIVERY PERFORMANCE
# =====================================

st.header("📦 Delivery Performance")

avg_delivery = 0
avg_promised = 0

if not valid_delivery.empty:

    avg_delivery = valid_delivery[
        "delivered_minutes"
    ].mean()

    avg_promised = valid_delivery[
        "promised_minutes"
    ].mean()

    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Average Delivery Time",
        f"{avg_delivery:.2f} min"
    )

    col2.metric(
        "Average Promised Time",
        f"{avg_promised:.2f} min"
    )

    col3.metric(
        "Delayed Orders",
        f"{delayed_orders:,}"
    )


# =====================================
# 14. MONTHLY ORDER TRENDS
# =====================================

st.header("📅 Monthly Order Trends")

monthly_data = filtered_orders.dropna(
    subset=["created_at_ist"]
).copy()

monthly_data["month"] = (
    monthly_data["created_at_ist"].dt.strftime("%Y-%m")
)

monthly_summary = (
    monthly_data.groupby("month")
    .size()
    .reset_index(name="total_orders")
)

if not monthly_summary.empty:

    fig = px.line(
        monthly_summary,
        x="month",
        y="total_orders",
        markers=True,
        title="Monthly Order Trends"
    )

    fig.update_traces(marker_color="#f472b6")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 15. PEAK DELIVERY HOURS
# =====================================

st.header("🕒 Peak Delivery Hours")

hourly_orders = filtered_orders.dropna(
    subset=["created_at_ist"]
).copy()

hourly_orders["order_hour"] = (
    hourly_orders["created_at_ist"].dt.hour
)

peak_hour_data = (
    hourly_orders.groupby("order_hour")
    .size()
    .reset_index(name="total_orders")
)

if not peak_hour_data.empty:

    peak_hour = peak_hour_data.loc[
        peak_hour_data["total_orders"].idxmax()
    ]

    st.metric(
        "Peak Order Hour",
        f"{int(peak_hour['order_hour']):02d}:00",
        f"{int(peak_hour['total_orders']):,} orders"
    )

    fig = px.bar(
        peak_hour_data,
        x="order_hour",
        y="total_orders",
        title="Peak Order Volume by Hour"
    )

    fig.update_traces(marker_color="#a3e635")

    st.plotly_chart(fig, width="stretch")


# =====================================
# 16. ADVANCED HOURLY TREND ANALYSIS
# =====================================

st.header("📈 Advanced Hourly Trend Analysis")

hourly_summary = pd.DataFrame()
best_hour = None
worst_hour = None

if not valid_delivery.empty:

    hourly_summary = (
        valid_delivery.groupby("order_hour")
        .agg(
            total_orders=("is_delayed", "size"),
            delayed_orders=("is_delayed", "sum")
        )
        .reset_index()
    )

    hourly_summary["delay_percentage"] = (
        hourly_summary["delayed_orders"] /
        hourly_summary["total_orders"] * 100
    )

    hourly_summary = hourly_summary.sort_values(
        "order_hour"
    )

    st.subheader("1. Hour-wise Total Delivered Orders")

    fig1 = px.bar(
        hourly_summary,
        x="order_hour",
        y="total_orders",
        text_auto=True,
        title="Total Delivered Orders by Hour"
    )

    fig1.update_traces(marker_color="#22d3ee")

    st.plotly_chart(fig1, width="stretch")

    st.subheader("2. Hour-wise Delayed Orders")

    fig2 = px.bar(
        hourly_summary,
        x="order_hour",
        y="delayed_orders",
        text_auto=True,
        title="Delayed Orders by Hour"
    )

    fig2.update_traces(marker_color="#ff7043")

    st.plotly_chart(fig2, width="stretch")

    st.subheader("3. Hour-wise Delay Percentage Trend")

    fig3 = px.line(
        hourly_summary,
        x="order_hour",
        y="delay_percentage",
        markers=True,
        title="Hourly Delay Percentage",
        text=hourly_summary["delay_percentage"].round(2)
    )

    fig3.update_traces(marker_color="#35d0ba")

    st.plotly_chart(fig3, width="stretch")

    best_hour = hourly_summary.loc[
        hourly_summary["delay_percentage"].idxmin()
    ]

    worst_hour = hourly_summary.loc[
        hourly_summary["delay_percentage"].idxmax()
    ]

    col1, col2 = st.columns(2)

    col1.metric(
        "Best Performing Hour",
        f"{int(best_hour['order_hour']):02d}:00",
        f"{best_hour['delay_percentage']:.2f}% delay"
    )

    col2.metric(
        "Worst Performing Hour",
        f"{int(worst_hour['order_hour']):02d}:00",
        f"{worst_hour['delay_percentage']:.2f}% delay"
    )

    st.subheader("Hourly Analysis Table")

    st.dataframe(
        hourly_summary,
        width="stretch"
    )

else:
    st.info("No valid delivery data available for hourly analysis.")


# =====================================
# 17. ADVANCED VISUAL ANALYSIS
# =====================================

st.header("📊 Advanced Visual Analysis")

charts = [
    ("City Wise Delay", "city_delay.png"),
    ("Hour Wise Delay", "hour_delay.png"),
    ("Day Wise Delay", "day_delay.png"),
    ("Top 10 Delayed Stores", "top_stores.png"),
    ("Top 10 Delayed Riders", "top_riders.png"),
    ("Hour Total Orders", "hour_total_orders.png"),
    ("Hour Delayed Orders", "hour_delayed_orders.png"),
    ("Hour Delay Trend", "hour_delay_trend.png")
]

for chart_title, chart_file in charts:

    chart_path = REPORT_DIR / chart_file

    if chart_path.exists():

        st.subheader(chart_title)

        st.image(
            str(chart_path),
            width="stretch"
        )


# =====================================
# 18. BUSINESS INSIGHTS
# =====================================

st.header("💡 Business Insights")

if not valid_delivery.empty:

    st.write(
        f"- Total valid delivery records: {len(valid_delivery):,}"
    )

    st.write(
        f"- Delayed orders: {delayed_orders:,}"
    )

    st.write(
        f"- Overall delay percentage: {delay_percentage:.2f}%"
    )

    if not store_summary.empty:

        highest_store = store_summary.sort_values(
            "delay_percentage",
            ascending=False
        ).iloc[0]

        st.write(
            f"- Highest delay store: {highest_store['store_id']} "
            f"({highest_store['delay_percentage']:.2f}%)"
        )

    if worst_hour is not None:

        st.write(
            f"- Highest delay hour: "
            f"{int(worst_hour['order_hour']):02d}:00"
        )

        st.write(
            f"- Best performing hour: "
            f"{int(best_hour['order_hour']):02d}:00"
        )


# =====================================
# 19. EXACT ANALYTICS
# =====================================

st.header("📌 Exact Analytics")

st.write(f"Total Orders: {total_orders:,}")
st.write(f"Total GMV: ₹{total_gmv:,.2f}")
st.write(f"Delivered Orders: {delivered_orders:,}")
st.write(f"Delayed Orders: {delayed_orders:,}")
st.write(f"Delay Percentage: {delay_percentage:.2f}%")


# =====================================
# 20. PYTHON RECOMMENDATION ENGINE
# =====================================

def generate_recommendations():

    recommendations = []

    if not store_summary.empty:

        top_delayed_stores = store_summary.sort_values(
            "delay_percentage",
            ascending=False
        ).head(3)

        text = "**Investigate stores with the highest delay percentages:**\n\n"

        for row in top_delayed_stores.itertuples():

            text += (
                f"- {row.store_id}: "
                f"{row.delay_percentage:.2f}% delay "
                f"({int(row.total_orders):,} orders)\n\n"
            )

        recommendations.append(text)

    if not rider_summary.empty:

        top_delayed_riders = rider_summary.sort_values(
            "delay_percentage",
            ascending=False
        ).head(3)

        text = "**Review riders with the highest delay percentages:**\n\n"

        for row in top_delayed_riders.itertuples():

            text += (
                f"- {row.rider_id}: "
                f"{row.delay_percentage:.2f}% delay "
                f"({int(row.total_orders):,} orders)\n\n"
            )

        recommendations.append(text)

    if not hourly_summary.empty:

        worst = hourly_summary.loc[
            hourly_summary["delay_percentage"].idxmax()
        ]

        recommendations.append(
            "**Investigate the hour with the highest delay percentage:**\n\n"
            f"- {int(worst['order_hour']):02d}:00 has "
            f"{worst['delay_percentage']:.2f}% delay."
        )

    if not peak_hour_data.empty:

        peak = peak_hour_data.loc[
            peak_hour_data["total_orders"].idxmax()
        ]

        recommendations.append(
            "**Analyze the peak order volume hour:**\n\n"
            f"- {int(peak['order_hour']):02d}:00 has "
            f"{int(peak['total_orders']):,} orders."
        )

    if not hourly_summary.empty and not peak_hour_data.empty:

        worst_hour_number = int(
            hourly_summary.loc[
                hourly_summary["delay_percentage"].idxmax()
            ]["order_hour"]
        )

        peak_hour_number = int(
            peak_hour_data.loc[
                peak_hour_data["total_orders"].idxmax()
            ]["order_hour"]
        )

        if worst_hour_number != peak_hour_number:

            recommendations.append(
                "**Compare peak order volume and highest delay hours:**\n\n"
                f"- Highest delay hour: {worst_hour_number:02d}:00.\n"
                f"- Peak order hour: {peak_hour_number:02d}:00.\n"
                "- Compare staffing and delivery operations during these hours."
            )

        else:

            recommendations.append(
                f"**Focus on {worst_hour_number:02d}:00:**\n\n"
                "- Both the peak order volume and highest delay percentage "
                "occur during this hour. Review operations during this period."
            )

    if not valid_delivery.empty:

        recommendations.append(
            "**Recommended business improvement actions:**\n\n"
            "- Monitor stores with high delay percentages regularly.\n"
            "- Review delivery performance of riders with high delay rates.\n"
            "- Track order volume and delivery delays during peak hours.\n"
            "- Compare performance after operational improvements."
        )

    return recommendations


# =====================================
# 21. DISPLAY RECOMMENDATIONS
# =====================================

st.header("🎯 AI Business Recommendations")

st.caption(
    "Recommendations generated using filtered data and Python Analytics."
)

if st.button("Generate 6 Recommendations"):

    recommendations = generate_recommendations()

    if recommendations:

        for index, recommendation in enumerate(
            recommendations,
            start=1
        ):

            with st.expander(
                f"Recommendation {index}",
                expanded=True
            ):

                st.markdown(recommendation)

        st.success(
            f"{len(recommendations)} recommendations generated successfully!"
        )

    else:

        st.warning(
            "Not enough data available to generate recommendations."
        )


# =====================================
# 22. BUSINESS REPORT DOWNLOAD
# =====================================

st.header("📥 Download Business Report")

report_lines = []

report_lines.append("ZIPPTO NIGHT OWL - BUSINESS REPORT")
report_lines.append("=" * 45)

report_lines.append(f"City: {selected_city}")
report_lines.append(f"Date Range: {start_date} to {end_date}")

report_lines.append("\nBUSINESS OVERVIEW")
report_lines.append("-" * 30)

report_lines.append(f"Total Orders: {total_orders:,}")
report_lines.append(f"Delivered Orders: {delivered_orders:,}")
report_lines.append(f"Total GMV: Rs. {total_gmv:,.2f}")
report_lines.append(f"Delayed Orders: {delayed_orders:,}")
report_lines.append(f"Delay Percentage: {delay_percentage:.2f}%")

report_lines.append("\nDELIVERY PERFORMANCE")
report_lines.append("-" * 30)

if not valid_delivery.empty:

    report_lines.append(
        f"Average Delivery Time: {avg_delivery:.2f} minutes"
    )

    report_lines.append(
        f"Average Promised Time: {avg_promised:.2f} minutes"
    )

else:
    report_lines.append("Delivery performance data not available.")

report_lines.append("\nTOP 5 STORES BY ORDER VOLUME")
report_lines.append("-" * 30)

if not store_summary.empty:

    report_lines.append(
        store_summary.sort_values(
            "total_orders",
            ascending=False
        ).head(5).to_string(index=False)
    )

else:
    report_lines.append("Store data not available.")

report_lines.append("\nTOP 5 RIDERS BY ORDER VOLUME")
report_lines.append("-" * 30)

if not rider_summary.empty:

    report_lines.append(
        rider_summary.sort_values(
            "total_orders",
            ascending=False
        ).head(5).to_string(index=False)
    )

else:
    report_lines.append("Rider data not available.")

report_lines.append("\nHOURLY DELIVERY ANALYSIS")
report_lines.append("-" * 30)

if not hourly_summary.empty:

    report_lines.append(
        hourly_summary.to_string(index=False)
    )

else:
    report_lines.append("Hourly data not available.")

report_lines.append("\nBUSINESS RECOMMENDATIONS")
report_lines.append("-" * 30)

recommendations = generate_recommendations()

if recommendations:

    for index, recommendation in enumerate(
        recommendations,
        start=1
    ):

        report_lines.append(f"\nRecommendation {index}")

        report_lines.append(
            recommendation.replace("**", "").replace("- ", "")
        )

else:
    report_lines.append("Recommendations not available.")

report_lines.append("\n" + "=" * 45)
report_lines.append("Report generated by Zippto Night Owl")

business_report = "\n".join(report_lines)

st.download_button(
    label="📥 Download Business Report",
    data=business_report,
    file_name="Zippto_Night_Owl_Business_Report.txt",
    mime="text/plain"
)

st.caption(
    "Report includes the currently selected city and date filters."
)


# =====================================
# 23. BUSINESS CONTEXT FOR AI
# =====================================

business_data = f"""
Zippto Night Owl Business Data

Total Orders: {total_orders}
Delivered Orders: {delivered_orders}
Total GMV: {total_gmv:.2f}
Delayed Orders: {delayed_orders}
Delay Percentage: {delay_percentage:.2f}%

Hourly Analysis:
{hourly_summary.to_string(index=False) if not hourly_summary.empty else "No hourly data"}

Store Analysis:
{store_summary.to_string(index=False) if not store_summary.empty else "No store data"}

Rider Analysis:
{rider_summary.to_string(index=False) if not rider_summary.empty else "No rider data"}
"""


# =====================================
# 24. PYTHON EXACT ANSWER ENGINE
# =====================================

def get_python_answer(question):

    q = question.lower().strip()

    if (
        "highest delay percentage" in q
        or "highest delay" in q
        or "most delayed hour" in q
        or "worst performing hour" in q
    ):

        if hourly_summary.empty:
            return "Hourly delivery data is not available."

        worst = hourly_summary.loc[
            hourly_summary["delay_percentage"].idxmax()
        ]

        return (
            f"### Highest Delay Hour\n\n"
            f"**Hour:** {int(worst['order_hour']):02d}:00\n\n"
            f"**Delay Percentage:** {worst['delay_percentage']:.2f}%\n\n"
            f"**Total Orders:** {int(worst['total_orders']):,}\n\n"
            f"**Delayed Orders:** {int(worst['delayed_orders']):,}\n\n"
            f"**Source: Python Analytics**"
        )

    if (
        "best performing hour" in q
        or "lowest delay percentage" in q
        or "least delayed hour" in q
    ):

        if hourly_summary.empty:
            return "Hourly delivery data is not available."

        best = hourly_summary.loc[
            hourly_summary["delay_percentage"].idxmin()
        ]

        return (
            f"### Best Performing Hour\n\n"
            f"**Hour:** {int(best['order_hour']):02d}:00\n\n"
            f"**Delay Percentage:** {best['delay_percentage']:.2f}%\n\n"
            f"**Source: Python Analytics**"
        )

    if (
        "peak order hour" in q
        or "highest order volume" in q
        or "most orders hour" in q
        or "peak hour" in q
    ):

        if not peak_hour_data.empty:

            peak = peak_hour_data.loc[
                peak_hour_data["total_orders"].idxmax()
            ]

            return (
                f"### Peak Order Volume Hour\n\n"
                f"**Hour:** {int(peak['order_hour']):02d}:00\n\n"
                f"**Total Orders:** {int(peak['total_orders']):,}\n\n"
                f"**Source: Python Analytics**"
            )

    if "total gmv" in q or "total revenue" in q:

        return (
            f"### Total GMV\n\n"
            f"**₹{total_gmv:,.2f}**\n\n"
            f"Source: Python Analytics"
        )

    if "total orders" in q:

        return (
            f"### Total Orders\n\n"
            f"**{total_orders:,}**\n\n"
            f"Source: Python Analytics"
        )

    if "delivered orders" in q:

        return (
            f"### Delivered Orders\n\n"
            f"**{delivered_orders:,}**\n\n"
            f"Source: Python Analytics"
        )

    if "delayed orders" in q:

        return (
            f"### Delayed Orders\n\n"
            f"**{delayed_orders:,}**\n\n"
            f"Source: Python Analytics"
        )

    if (
        "overall delay percentage" in q
        or "overall delay rate" in q
    ):

        return (
            f"### Overall Delay Percentage\n\n"
            f"**{delay_percentage:.2f}%**\n\n"
            f"Source: Python Analytics"
        )

    return None


# =====================================
# 25. AI CHATBOT
# =====================================

st.header("🤖 AI Business Intelligence Assistant")

st.caption(
    "Powered by local Qwen 2.5:3B AI and Python Analytics"
)

question = st.text_input(
    "Ask a question about your business data:"
)

if st.button("Ask AI"):

    if question.strip():

        with st.spinner("Analyzing business data..."):

            try:

                answer = get_python_answer(question)

                if answer is not None:

                    st.markdown(answer)

                else:

                    answer = ask_ai(
                        question,
                        business_data
                    )

                    st.markdown(answer)

                    st.caption("Source: Qwen AI")

            except Exception as e:

                st.error(f"AI Error: {e}")

    else:

        st.warning("Please enter a question.")


# =====================================
# 26. FINAL MESSAGE
# =====================================

st.divider()

st.success(
    "Zippto Night Owl Analytics Dashboard Loaded Successfully!"
)
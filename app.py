
import streamlit as st
import pandas as pd
import plotly.express as px

# ---------------- PAGE CONFIG ----------------

st.set_page_config(
    page_title="Automobile Sales Dashboard",
    page_icon="🚗",
    layout="wide"
)

# ---------------- LIGHT THEME ----------------

st.markdown("""
<style>
.stApp {
    background-color: #F5F7FB;
    color: #1E293B;
}

[data-testid="stSidebar"] {
    background-color: #FFFFFF;
}

[data-testid="stSidebar"] label,
[data-testid="stSidebar"] p,
[data-testid="stSidebar"] span {
    color: #1E293B !important;
}

[data-testid="stMetric"] {
    background-color: #FFFFFF !important;
    padding: 20px;
    border-radius: 12px;
    border: 1px solid #E2E8F0;
}

[data-testid="stMetricLabel"] p {
    color: #64748B !important;
}

[data-testid="stMetricValue"] {
    color: #17365D !important;
}

h1, h2, h3 {
    color: #17365D !important;
}

[data-baseweb="select"] > div {
    background-color: #FFFFFF !important;
    color: #1E293B !important;
    border-color: #CBD5E1 !important;
}

[data-baseweb="tag"] {
    background-color: #DBEAFE !important;
    color: #1E40AF !important;
}

</style>
""", unsafe_allow_html=True)

# ---------------- LOAD DATA ----------------

@st.cache_data
def load_data():
    df = pd.read_csv("automobile_sales.csv")
    df["Sales_Date"] = pd.to_datetime(df["Sales_Date"])
    df["Revenue"] = df["Selling_Price"] * df["Units_Sold"]
    return df

try:
    df = load_data()
except Exception as e:
    st.error(f"Dataset loading failed: {e}")
    st.stop()

# ---------------- HEADER ----------------

st.title("🚗 Automobile Sales & Performance Dashboard")
st.markdown(
    "### Business Intelligence | Sales Analytics | Performance Overview"
)

st.caption("Interactive analysis of 1,000 synthetic automobile sales records.")

st.divider()

# ---------------- SIDEBAR FILTERS ----------------

st.sidebar.title("📊 Dashboard Filters")

brands = st.sidebar.multiselect(
    "Select Brand",
    options=sorted(df["Brand"].unique()),
    default=sorted(df["Brand"].unique())
)

fuel_types = st.sidebar.multiselect(
    "Select Fuel Type",
    options=sorted(df["Fuel_Type"].unique()),
    default=sorted(df["Fuel_Type"].unique())
)

regions = st.sidebar.multiselect(
    "Select Region",
    options=sorted(df["Region"].unique()),
    default=sorted(df["Region"].unique())
)

vehicle_types = st.sidebar.multiselect(
    "Select Vehicle Type",
    options=sorted(df["Vehicle_Type"].unique()),
    default=sorted(df["Vehicle_Type"].unique())
)

filtered_df = df[
    (df["Brand"].isin(brands)) &
    (df["Fuel_Type"].isin(fuel_types)) &
    (df["Region"].isin(regions)) &
    (df["Vehicle_Type"].isin(vehicle_types))
]

if filtered_df.empty:
    st.warning("No data available for selected filters.")
    st.stop()

# ---------------- KPI METRICS ----------------

# ---------------- KPI METRICS ----------------

total_revenue = filtered_df["Revenue"].sum()
total_units = filtered_df["Units_Sold"].sum()
avg_price = filtered_df["Selling_Price"].mean()
avg_rating = filtered_df["Customer_Rating"].mean()

def format_inr(value):
    if value >= 10000000:
        return f"₹{value / 10000000:.2f} Cr"
    elif value >= 100000:
        return f"₹{value / 100000:.2f} L"
    else:
        return f"₹{value:,.0f}"

col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Total Revenue",
    format_inr(total_revenue)
)

col2.metric(
    "Total Vehicles Sold",
    f"{total_units:,}"
)

col3.metric(
    "Average Selling Price",
    format_inr(avg_price)
)

col4.metric(
    "Average Customer Rating",
    f"{avg_rating:.2f} / 5"
)

# ---------------- CHART 1 ----------------

st.subheader("📈 Brand-wise Revenue Analysis")

brand_sales = (
    filtered_df.groupby("Brand")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

fig1 = px.bar(
    brand_sales,
    x="Brand",
    y="Revenue",
    color="Brand",
    text_auto=".2s",
    title="Revenue by Automobile Brand"
)

fig1.update_layout(
    template="plotly_white",
    showlegend=False,
    xaxis_title="Brand",
    yaxis_title="Revenue (₹)"
)

st.plotly_chart(fig1, use_container_width=True)

# ---------------- CHART 2 & 3 ----------------

col1, col2 = st.columns(2)

with col1:
    st.subheader("⛽ Fuel Type Distribution")

    fuel_data = (
        filtered_df.groupby("Fuel_Type")["Units_Sold"]
        .sum()
        .reset_index()
    )

    fig2 = px.pie(
        fuel_data,
        names="Fuel_Type",
        values="Units_Sold",
        hole=0.45,
        title="Vehicles Sold by Fuel Type"
    )

    fig2.update_layout(template="plotly_white")
    st.plotly_chart(fig2, use_container_width=True)

with col2:
    st.subheader("🚘 Vehicle Type Analysis")

    vehicle_data = (
        filtered_df.groupby("Vehicle_Type")["Units_Sold"]
        .sum()
        .reset_index()
    )

    fig3 = px.bar(
        vehicle_data,
        x="Vehicle_Type",
        y="Units_Sold",
        color="Vehicle_Type",
        text_auto=True,
        title="Sales by Vehicle Type"
    )

    fig3.update_layout(
        template="plotly_white",
        showlegend=False
    )

    st.plotly_chart(fig3, use_container_width=True)

# ---------------- CHART 4 ----------------

st.subheader("🌍 Region-wise Revenue")

region_data = (
    filtered_df.groupby("Region")["Revenue"]
    .sum()
    .reset_index()
    .sort_values("Revenue", ascending=False)
)

fig4 = px.bar(
    region_data,
    x="Region",
    y="Revenue",
    color="Region",
    text_auto=".2s",
    title="Revenue by Region"
)

fig4.update_layout(template="plotly_white", showlegend=False)
st.plotly_chart(fig4, use_container_width=True)

# ---------------- CHART 5 ----------------

st.subheader("📅 Monthly Sales Trend")

monthly_data = (
    filtered_df.set_index("Sales_Date")
    .resample("MS")["Units_Sold"]
    .sum()
    .reset_index()
)

fig5 = px.line(
    monthly_data,
    x="Sales_Date",
    y="Units_Sold",
    markers=True,
    title="Monthly Vehicle Sales"
)

fig5.update_layout(
    template="plotly_white",
    xaxis_title="Month",
    yaxis_title="Units Sold"
)

st.plotly_chart(fig5, use_container_width=True)

# ---------------- CHART 6 ----------------

st.subheader("💰 Selling Price Distribution")

fig6 = px.histogram(
    filtered_df,
    x="Selling_Price",
    nbins=30,
    color="Vehicle_Type",
    title="Selling Price Distribution"
)

fig6.update_layout(
    template="plotly_white",
    xaxis_title="Selling Price (₹)",
    yaxis_title="Number of Records"
)

st.plotly_chart(fig6, use_container_width=True)

# ---------------- CHART 7 ----------------

st.subheader("⭐ Customer Rating Analysis")

rating_data = (
    filtered_df.groupby("Brand")["Customer_Rating"]
    .mean()
    .reset_index()
)

fig7 = px.bar(
    rating_data,
    x="Brand",
    y="Customer_Rating",
    color="Customer_Rating",
    text_auto=".2f",
    title="Average Customer Rating by Brand"
)

fig7.update_layout(
    template="plotly_white",
    yaxis_range=[0, 5]
)

st.plotly_chart(fig7, use_container_width=True)

# ---------------- DATA TABLE ----------------

st.subheader("📋 Automobile Sales Data")

st.dataframe(
    filtered_df,
    use_container_width=True,
    hide_index=True
)

# ---------------- DOWNLOAD ----------------

csv = filtered_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="⬇️ Download Filtered Sales Data",
    data=csv,
    file_name="automobile_sales_report.csv",
    mime="text/csv"
)

# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    "<center>Automobile Sales Analysis | Data Analytics Project</center>",
    unsafe_allow_html=True
)

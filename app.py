import streamlit as st
import pandas as pd
from pathlib import Path

# --------------------------------------------------
# Page configuration
# --------------------------------------------------
st.set_page_config(
    page_title="Customer Intelligence & Revenue Optimization",
    page_icon="📊",
    layout="wide",
    initial_sidebar_state="collapsed",
)

DATA_DIR = Path(__file__).parent / "processed"

# --------------------------------------------------
# Dashboard styling
# --------------------------------------------------
st.markdown(
    """
    <style>
    :root {
        --bg: #10121b;
        --surface: #1b1e2b;
        --surface-2: #222638;
        --border: #30364b;
        --text: #edf0fa;
        --muted: #a4abc2;
        --purple: #8b5cf6;
        --cyan: #22d3ee;
    }
    .stApp { background: var(--bg); color: var(--text); }
    [data-testid="stHeader"] { background: rgba(16,18,27,.92); }
    [data-testid="stSidebar"] { background: #171a26; }
    [data-testid="stSidebar"] * { color: var(--text); }
    .block-container { padding-top: 1.2rem; padding-bottom: 2.5rem; max-width: 1600px; }
    .dashboard-header {
        background: linear-gradient(115deg, #24283a 0%, #34245b 58%, #17435a 100%);
        border: 1px solid #414765; color: white; padding: 1.5rem 1.65rem 1.35rem;
        border-radius: 18px; margin-bottom: 1rem; text-align: center;
        box-shadow: 0 12px 35px rgba(0,0,0,.22);
    }
    .dashboard-header h1 {
        color: #fff; font-size: 2rem; font-weight: 850; margin: 0; padding: 0;
        letter-spacing: -.025em; text-align: center;
    }
    .header-underline {
        width: 100%; height: 7px;
        background: linear-gradient(90deg, #8b5cf6 0%, #22d3ee 100%);
        border-radius: 999px; margin: 1rem auto 0;
        box-shadow: 0 0 14px rgba(139,92,246,.35);
    }
    .section-title { color: #f1edff; font-size: 1.25rem; font-weight: 750; margin: .2rem 0 .8rem; }
    h2, h3, h4, p, label, .stMarkdown { color: var(--text); }
    .stCaption, [data-testid="stCaptionContainer"] { color: var(--muted) !important; }
    div[data-testid="stMetric"] {
        background: linear-gradient(145deg, #202437, #191c29); border: 1px solid var(--border);
        border-radius: 15px; padding: 1rem 1.1rem; min-height: 112px;
        box-shadow: 0 5px 18px rgba(0,0,0,.16); transition: transform .15s ease, border-color .15s ease;
    }
    div[data-testid="stMetric"]:hover { transform: translateY(-2px); border-color: #6554a8; }
    div[data-testid="stMetric"] label { color: #aeb5cc !important; font-size: .83rem; }
    div[data-testid="stMetric"] [data-testid="stMetricValue"] { color: #f5f6ff !important; font-size: 1.65rem; font-weight: 750; }
    div[data-testid="stMetric"] [data-testid="stMetricDelta"] { font-size: .78rem; }
    div[data-testid="stVerticalBlockBorderWrapper"] {
        background: var(--surface); border: 1px solid var(--border); border-radius: 16px;
        padding: .9rem 1rem; box-shadow: 0 6px 20px rgba(0,0,0,.12);
    }
    div[data-testid="stDataFrame"] { border: 1px solid var(--border); border-radius: 12px; overflow: hidden; background: var(--surface); }
    div[data-testid="stSelectbox"] label, div[data-testid="stTextInput"] label { color: #c5cbe0 !important; font-weight: 600; }
    div[data-testid="stSelectbox"] [data-baseweb="select"] > div { background: #252a3b; border-color: #3a4058; color: var(--text); }
    hr { border-color: var(--border); }
    /* Horizontal page navigation under the dashboard title */
    div[data-testid="stRadio"] > label { display: none; }
    div[data-testid="stRadio"] > div { display: flex; flex-direction: row; flex-wrap: wrap; gap: .45rem; }
    div[data-testid="stRadio"] label {
        background: #1d2130; border: 1px solid #343a50; border-radius: 999px;
        padding: .48rem .9rem; color: #c8cee3 !important; margin: 0;
    }
    div[data-testid="stRadio"] label:has(input:checked) { background: linear-gradient(100deg, #7046e8, #3b82f6); border-color: #8b74f8; color: white !important; }
    div[data-testid="stRadio"] label p { color: inherit !important; }
    /* Keep callout text readable on the dark dashboard */
    div[data-testid="stAlert"] { border-radius: 12px; }
    div[data-testid="stAlert"] p, div[data-testid="stAlert"] span { color: #edf0fa !important; opacity: 1 !important; }
    /* Charts stay visually contained; scrolling should move the page, not alter chart data. */
    [data-testid="stVegaLiteChart"], [data-testid="stArrowVegaLiteChart"], [data-testid="stPlotlyChart"] { overflow: hidden; pointer-events: none; }
    </style>
    """,
    unsafe_allow_html=True,
)

# --------------------------------------------------
# Load prepared data
# --------------------------------------------------
@st.cache_data
def load_data():
    kpis = pd.read_csv(DATA_DIR / "business_kpis.csv")
    monthly = pd.read_csv(DATA_DIR / "monthly_revenue_summary.csv")
    products = pd.read_csv(DATA_DIR / "top_retail_products_summary.csv")
    customers = pd.read_csv(DATA_DIR / "customer_app_data.csv")
    recommendations = pd.read_csv(
        DATA_DIR / "personalized_product_recommendations.csv"
    )
    evaluation = pd.read_csv(
        DATA_DIR / "recommendation_evaluation_summary.csv"
    )

    customers["CustomerID"] = customers["CustomerID"].astype(int)
    recommendations["CustomerID"] = recommendations["CustomerID"].astype(int)
    monthly["YearMonth"] = pd.to_datetime(monthly["YearMonth"])

    return kpis, monthly, products, customers, recommendations, evaluation


kpis, monthly, products, customers, recommendations, evaluation = load_data()

# --------------------------------------------------
# Header and navigation
# --------------------------------------------------
st.markdown(
    """
    <div class="dashboard-header">
        <h1>CUSTOMER INTELLIGENCE &amp; REVENUE OPTIMIZATION</h1>
        <div class="header-underline"></div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Horizontal in-dashboard page navigation directly below the title.
st.radio(
    "Choose a dashboard page",
    [
        "Business Overview",
        "Data Analysis",
        "Customer Explorer",
        "Product Recommendations",
        "Model Performance",
    ],
    horizontal=True,
    label_visibility="collapsed",
    key="dashboard_page",
)
page = st.session_state.dashboard_page

# --------------------------------------------------
# Business Overview
# --------------------------------------------------
if page == "Business Overview":
    kpi_values = dict(zip(kpis["Metric"], kpis["Value"]))

    st.markdown('<div class="section-title">Business Overview</div>', unsafe_allow_html=True)
    col1, col2, col3, col4 = st.columns(4)

    col1.metric("Total Revenue", f"£{kpi_values['Total Revenue'] / 1_000_000:.2f}M")
    col2.metric("Total Orders", f"{kpi_values['Total Orders']:,.0f}")
    col3.metric("Identified Customers", f"{kpi_values['Identified Customers']:,.0f}")
    col4.metric("Average Order Value", f"£{kpi_values['Average Order Value']:,.2f}")

    st.caption(
        "Revenue and order totals include transactions without a customer ID. "
        "Identified customer count includes only customers with an ID."
    )

    left_panel, right_panel = st.columns([1.65, 1], gap="medium")

    with left_panel:
        with st.container(border=True):
            st.markdown("**Monthly Revenue Trend**")
            monthly_chart = monthly.sort_values("YearMonth").set_index("YearMonth")
            st.line_chart(monthly_chart["Revenue"], height=300)

    with right_panel:
        with st.container(border=True):
            st.markdown("**Customer Segment Distribution**")
            segment_counts = (
                customers["CustomerSegment"]
                .value_counts()
                .rename_axis("Customer Segment")
                .to_frame("Customers")
                .sort_values("Customers")
            )
            st.bar_chart(segment_counts, horizontal=True, height=300)

    with st.container(border=True):
        st.markdown("**Top Products by Revenue**")
        products_display = products[
            ["Description", "Revenue", "QuantitySold", "Orders"]
        ].copy()
        products_display["Revenue"] = products_display["Revenue"].map(
            lambda value: f"£{value:,.2f}"
        )
        st.dataframe(
            products_display,
            use_container_width=True,
            hide_index=True,
            height=360,
        )

# --------------------------------------------------
# Data Analysis — descriptive analysis of available prepared data
# --------------------------------------------------
elif page == "Data Analysis":
    st.markdown('<div class="section-title">Data Analysis</div>', unsafe_allow_html=True)
    st.caption(
        "Descriptive analysis of the prepared Online Retail II data available to this dashboard. "
        "This page summarizes observed data; it does not introduce additional predictions."
    )

    kpi_values = dict(zip(kpis["Metric"], kpis["Value"]))
    st.markdown("**Dataset Summary**")
    summary_cols = st.columns(4)
    summary_cols[0].metric("Recorded Revenue", f"£{kpi_values['Total Revenue'] / 1_000_000:.2f}M")
    summary_cols[1].metric("Recorded Orders", f"{kpi_values['Total Orders']:,.0f}")
    summary_cols[2].metric("Customers with ID", f"{kpi_values['Identified Customers']:,.0f}")
    summary_cols[3].metric("Average Order Value", f"£{kpi_values['Average Order Value']:,.2f}")
    st.caption(
        "Revenue and order totals include transactions without a customer ID; customer-level "
        "analysis includes only records with an identified customer."
    )

    analysis_left, analysis_right = st.columns(2, gap="medium")
    with analysis_left:
        with st.container(border=True):
            st.markdown("**Monthly Revenue — Trend and Volume**")
            monthly_plot = monthly.sort_values("YearMonth").set_index("YearMonth")
            st.area_chart(monthly_plot[["Revenue"]], height=260)
            st.caption("Area chart highlights the scale of recorded revenue over time.")
    with analysis_right:
        with st.container(border=True):
            st.markdown("**Customers by Segment**")
            segment_counts = customers["CustomerSegment"].value_counts().sort_values()
            st.bar_chart(segment_counts, horizontal=True, height=260)
            st.caption("Horizontal bars compare the size of each customer group.")

    analysis_left, analysis_right = st.columns(2, gap="medium")
    with analysis_left:
        with st.container(border=True):
            st.markdown("**Customer Purchase Recency**")
            st.caption("Distribution of days since each identified customer's latest recorded purchase.")
            st.bar_chart(
                customers["Recency"].clip(upper=customers["Recency"].quantile(0.95))
                .round(-1).value_counts().sort_index().rename_axis("Days since last purchase").to_frame("Customers"),
                height=280,
            )
    with analysis_right:
        with st.container(border=True):
            st.markdown("**Past Customer Spend Distribution**")
            st.caption("Customer spend is skewed, so values are grouped into spend bands for readability.")
            spend_bins = pd.cut(
                customers["Monetary"],
                bins=[-1, 100, 500, 1000, 5000, 10000, float("inf")],
                labels=["£0–£100", "£100–£500", "£500–£1k", "£1k–£5k", "£5k–£10k", "£10k+"],
                include_lowest=True,
            )
            spend_counts = spend_bins.value_counts(sort=False).rename_axis("Past spend band").to_frame("Customers")
            st.bar_chart(spend_counts, height=280)

    analysis_left, analysis_right = st.columns(2, gap="medium")
    with analysis_left:
        with st.container(border=True):
            st.markdown("**Purchase Frequency Distribution**")
            freq = customers["Frequency"].clip(upper=customers["Frequency"].quantile(0.95)).round().value_counts().sort_index()
            st.line_chart(freq.rename_axis("Recorded purchases").to_frame("Customers"), height=260)
            st.caption("Shows how frequently identified customers purchased; extreme values are capped for readability.")
    with analysis_right:
        with st.container(border=True):
            st.markdown("**Customer Spend vs. Purchase Frequency**")
            scatter_data = customers[["Frequency", "Monetary"]].dropna().copy()
            scatter_data = scatter_data.sample(min(1500, len(scatter_data)), random_state=42)
            scatter_data["Monetary"] = scatter_data["Monetary"].clip(upper=scatter_data["Monetary"].quantile(0.95))
            st.scatter_chart(scatter_data, x="Frequency", y="Monetary", height=260)
            st.caption("Each point represents a customer; spend is capped at the 95th percentile to reduce outlier compression.")

    with st.container(border=True):
        st.markdown("**Top Products by Recorded Revenue**")
        product_view = products[["Description", "Revenue", "QuantitySold", "Orders"]].copy()
        product_view["Revenue"] = product_view["Revenue"].map(lambda value: f"£{value:,.2f}")
        st.dataframe(product_view, use_container_width=True, hide_index=True, height=320)

    with st.container(border=True):
        st.markdown("**Customer Purchase Summary**")
        customer_summary = pd.DataFrame({
            "Measure": ["Days since last purchase", "Recorded purchases", "Past customer spend", "Customer tenure (days)", "Unique products purchased"],
            "Average": [customers["Recency"].mean(), customers["Frequency"].mean(), customers["Monetary"].mean(), customers["CustomerTenure"].mean(), customers["UniqueProducts"].mean()],
            "Median": [customers["Recency"].median(), customers["Frequency"].median(), customers["Monetary"].median(), customers["CustomerTenure"].median(), customers["UniqueProducts"].median()],
        })
        customer_summary["Average"] = customer_summary["Average"].map(lambda value: f"{value:,.2f}")
        customer_summary["Median"] = customer_summary["Median"].map(lambda value: f"{value:,.2f}")
        st.dataframe(customer_summary, use_container_width=True, hide_index=True)

# --------------------------------------------------
# Customer Explorer
# --------------------------------------------------
elif page == "Customer Explorer":
    st.markdown('<div class="section-title">Customer Explorer</div>', unsafe_allow_html=True)

    customer_ids = sorted(customers["CustomerID"].unique())
    selected_customer_id = st.selectbox("Select a Customer ID", customer_ids)
    customer = customers.loc[
        customers["CustomerID"] == selected_customer_id
    ].iloc[0]

    st.markdown(f"#### Customer {selected_customer_id}")
    st.caption(f"Segment: {customer['CustomerSegment']}")

    col1, col2, col3, col4 = st.columns(4)
    col1.metric("Days Since Last Purchase", f"{customer['Recency']:,.0f} days", help="Recency: days since this customer’s latest recorded purchase. Lower means more recent.")
    col2.metric("Number of Purchases", f"{customer['Frequency']:,.0f} orders", help="Frequency: number of recorded purchases/orders in the analysis period.")
    col3.metric("Past Customer Spend", f"£{customer['Monetary']:,.2f}", help="Historical Monetary Value: total recorded customer spend in the analysis period.")
    col4.metric("Estimated Revenue: Next 6 Months", f"£{customer['PredictedRevenue6M']:,.2f}", help="A model estimate based on historical customer features, not guaranteed future spend.")

    col5, col6, col7, col8 = st.columns(4)
    col5.metric("Total Quantity", f"{customer['TotalQuantity']:,.0f}")
    col6.metric("Unique Products", f"{customer['UniqueProducts']:,.0f}")
    col7.metric("Time as a Customer", f"{customer['CustomerTenure']:,.0f} days", help="Customer Tenure: recorded time between the customer’s first and most recent purchase.")
    col8.metric("Average Order Value", f"£{customer['AverageOrderValue']:,.2f}")

    st.caption(
        "Predicted revenue is a model estimate based on historical customer features, "
        "not a guaranteed future spend. Technical names: Recency = days since last purchase; "
        "Monetary = past spend; Tenure = recorded time as a customer."
    )

# --------------------------------------------------
# Product Recommendations
# --------------------------------------------------
elif page == "Product Recommendations":
    st.markdown('<div class="section-title">Product Recommendations</div>', unsafe_allow_html=True)

    customer_ids_with_recommendations = sorted(
        recommendations["CustomerID"].unique()
    )
    selected_customer_id = st.selectbox(
        "Select a Customer ID",
        customer_ids_with_recommendations,
    )

    customer_recommendations = recommendations.loc[
        recommendations["CustomerID"] == selected_customer_id
    ].copy()

    customer_segment = customers.loc[
        customers["CustomerID"] == selected_customer_id,
        "CustomerSegment",
    ]

    if not customer_segment.empty:
        st.caption(f"Customer segment: {customer_segment.iloc[0]}")

    with st.container(border=True):
        st.markdown(f"**Recommended Products for Customer {selected_customer_id}**")
        if customer_recommendations.empty:
            st.info("No recommendations are available for this customer.")
        else:
            display_recommendations = customer_recommendations[
                [
                    "Recommended_Product",
                    "Product_Description",
                    "Confidence",
                    "Lift",
                    "Support",
                ]
            ].copy()

            display_recommendations = display_recommendations.rename(
                columns={
                    "Recommended_Product": "Product Code",
                    "Product_Description": "Product",
                    "Confidence": "Chance of Buying Together",
                    "Lift": "Recommendation Strength",
                    "Support": "Product Pair Popularity",
                }
            )
            display_recommendations["Chance of Buying Together"] = (
                display_recommendations["Chance of Buying Together"] * 100
            ).map(lambda value: f"{value:.2f}%")
            display_recommendations["Product Pair Popularity"] = (
                display_recommendations["Product Pair Popularity"] * 100
            ).map(lambda value: f"{value:.2f}%")
            display_recommendations["Recommendation Strength"] = display_recommendations["Recommendation Strength"].map(
                lambda value: f"{value:.2f}"
            )

            st.dataframe(
                display_recommendations,
                use_container_width=True,
                hide_index=True,
            )

    st.markdown("**Recommendation terms**")
    st.markdown(
        "- **Chance of Buying Together (Confidence):** Of transactions containing the first product, "
        "the percentage that also contain the recommended product."
    )
    st.markdown(
        "- **Recommendation Strength (Lift):** How much more often the products occur together "
        "than expected by chance. A value above 1 indicates a stronger-than-expected association."
    )
    st.markdown(
        "- **Product Pair Popularity (Support):** The percentage of all transactions that contain "
        "both products."
    )

    st.warning(
        "These prototype recommendations were generated using rules mined from "
        "the full dataset. They are shown for demonstration; the Model Performance "
        "page reports the separate temporal holdout evaluation."
    )

# --------------------------------------------------
# Model Performance
# --------------------------------------------------
elif page == "Model Performance":
    st.markdown('<div class="section-title">Recommendation Model Performance</div>', unsafe_allow_html=True)
    st.write(
        "The recommender was evaluated on a temporal holdout period and "
        "compared with a popularity-based baseline."
    )

    evaluation_display = evaluation.copy()
    metric_columns = ["Recall@5", "Precision@5", "Hit Rate@5", "Coverage"]
    for column in metric_columns:
        evaluation_display[column] = (
            evaluation_display[column] * 100
        ).map(lambda value: f"{value:.2f}%")
    evaluation_display = evaluation_display.rename(columns={
        "Recall@5": "Relevant Products Found in Top 5",
        "Precision@5": "Relevant Recommendations in Top 5",
        "Hit Rate@5": "Customers with a Relevant Top-5 Recommendation",
        "Coverage": "Customers Receiving Recommendations",
    })

    with st.container(border=True):
        st.dataframe(
            evaluation_display,
            use_container_width=True,
            hide_index=True,
        )

    with st.container(border=True):
        st.markdown("**Metric Definitions**")
        st.markdown(
            """
            - **Relevant Products Found in Top 5 (Recall@5):** How much of the relevant held-out product set appeared among the five recommendations.
            - **Relevant Recommendations in Top 5 (Precision@5):** Share of the five recommendations that were relevant.
            - **Customers with a Relevant Top-5 Recommendation (Hit Rate@5):** Share of evaluated customers who received at least one relevant product in their top five.
            - **Customers Receiving Recommendations (Coverage):** Share of evaluated customers for whom the system produced recommendations.
            """
        )

    st.info(
        "The association-rule recommender improves Recall@5, Precision@5, and "
        "Hit Rate@5 over the popularity baseline, with slightly lower coverage. "
        "Recommendation quality is promising but remains modest."
    )

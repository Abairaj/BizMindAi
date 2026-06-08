import sys
from pathlib import Path

project_root = Path(__file__).parent.parent
sys.path.append(str(project_root))

import streamlit as st
import pandas as pd
import plotly.express as px

from backend.ml.forecasting import forecast_sales
from backend.nlp.query_processor import process_query
from backend.services.business_score import calculate_business_score
from backend.services.report_generator import generate_report

# ====================================
# PAGE CONFIG
# ====================================

st.set_page_config(
    page_title="BizMind AI",
    page_icon="📊",
    layout="wide"
)

st.title("📊 BizMind AI")
st.subheader("AI Business Intelligence Assistant")

# ====================================
# FILE UPLOAD
# ====================================

uploaded_file = st.file_uploader(
    "Upload Sales Dataset",
    type=["csv", "xlsx"]
)

if uploaded_file:

    try:

        if uploaded_file.name.endswith(".csv"):
            df = pd.read_csv(uploaded_file)
        else:
            df = pd.read_excel(uploaded_file)

        st.success("Dataset uploaded successfully!")

    except Exception as e:

        st.error(f"Error reading file: {e}")
        st.stop()

    # ====================================
    # DATA VALIDATION
    # ====================================

    required_columns = [
        "Date",
        "Product",
        "Region",
        "Quantity",
        "Revenue"
    ]

    missing_columns = [
        col
        for col in required_columns
        if col not in df.columns
    ]

    if missing_columns:

        st.error(
            f"Missing columns: {', '.join(missing_columns)}"
        )
        st.stop()

    # ====================================
    # DATA PREPARATION
    # ====================================

    df["Date"] = pd.to_datetime(df["Date"])

    total_revenue = df["Revenue"].sum()

    total_quantity = df["Quantity"].sum()

    top_product = (
        df.groupby("Product")["Revenue"]
        .sum()
        .idxmax()
    )

    region_revenue = (
        df.groupby("Region")["Revenue"]
        .sum()
        .sort_values(ascending=False)
    )

    highest_region = region_revenue.idxmax()

    highest_region_revenue = region_revenue.max()

    business_score = calculate_business_score(
        total_revenue,
        total_quantity
    )

    monthly_sales = (
        df.groupby(
            df["Date"].dt.to_period("M")
        )["Revenue"]
        .sum()
    )

    monthly_sales.index = monthly_sales.index.astype(str)

    predictions = forecast_sales(
        monthly_sales,
        future_months=3
    )

    report_text = generate_report(
        total_revenue,
        total_quantity,
        top_product,
        highest_region,
        business_score,
        predictions
    )

    # ====================================
    # TABS
    # ====================================

    tab1, tab2, tab3, tab4, tab5 = st.tabs([
        "📈 Overview",
        "📦 Products",
        "🌍 Regions",
        "🤖 AI Assistant",
        "📄 Reports"
    ])

    # ====================================
    # OVERVIEW TAB
    # ====================================

    with tab1:

        st.header("Business Overview")

        col1, col2, col3, col4 = st.columns(4)

        col1.metric(
            "Total Revenue",
            f"₹{total_revenue:,.0f}"
        )

        col2.metric(
            "Units Sold",
            f"{total_quantity:,}"
        )

        col3.metric(
            "Top Product",
            top_product
        )

        col4.metric(
            "Business Health Score",
            f"{business_score}/100"
        )

        st.divider()

        st.subheader("Dataset Preview")

        st.dataframe(
            df,
            use_container_width=True
        )

        st.divider()

        st.subheader("Monthly Revenue Trend")

        st.line_chart(monthly_sales)

        st.divider()

        st.subheader("📈 Revenue Forecast")

        forecast_df = pd.DataFrame({
            "Future Month": [
                "Month 1",
                "Month 2",
                "Month 3"
            ],
            "Predicted Revenue": predictions
        })

        st.dataframe(
            forecast_df,
            use_container_width=True
        )

        st.line_chart(
            forecast_df.set_index(
                "Future Month"
            )
        )

        growth = (
            predictions[-1]
            - monthly_sales.values[-1]
        )

        if growth > 0:

            st.success(
                f"""
Forecast indicates growth.

Expected increase:
₹{growth:,.0f}

Recommendation:
Increase inventory and prepare
for higher demand.
"""
            )

        else:

            st.warning(
                f"""
Forecast indicates declining revenue.

Expected change:
₹{growth:,.0f}

Recommendation:
Review pricing and marketing
strategy.
"""
            )

        st.divider()

        st.subheader("AI Business Insights")

        st.info(
            f"""
📈 Highest Revenue Region: {highest_region}

💰 Revenue Generated: ₹{highest_region_revenue:,.0f}

🏆 Best Product: {top_product}

📊 Total Revenue: ₹{total_revenue:,.0f}
"""
        )

    # ====================================
    # PRODUCTS TAB
    # ====================================

    with tab2:

        st.header("Product Analysis")

        product_revenue_df = (
            df.groupby("Product")["Revenue"]
            .sum()
            .reset_index()
            .sort_values(
                by="Revenue",
                ascending=False
            )
        )

        fig_product = px.bar(
            product_revenue_df,
            x="Product",
            y="Revenue",
            title="Revenue by Product"
        )

        st.plotly_chart(
            fig_product,
            use_container_width=True
        )

        top_products = (
            df.groupby("Product")
            .agg({
                "Revenue": "sum",
                "Quantity": "sum"
            })
            .sort_values(
                by="Revenue",
                ascending=False
            )
            .reset_index()
        )

        st.dataframe(
            top_products,
            use_container_width=True
        )

    # ====================================
    # REGIONS TAB
    # ====================================

    with tab3:

        st.header("Regional Analysis")

        region_revenue_df = (
            df.groupby("Region")["Revenue"]
            .sum()
            .reset_index()
            .sort_values(
                by="Revenue",
                ascending=False
            )
        )

        fig_bar = px.bar(
            region_revenue_df,
            x="Region",
            y="Revenue",
            title="Revenue by Region"
        )

        st.plotly_chart(
            fig_bar,
            use_container_width=True
        )

        fig_pie = px.pie(
            region_revenue_df,
            names="Region",
            values="Revenue",
            title="Revenue Distribution by Region"
        )

        st.plotly_chart(
            fig_pie,
            use_container_width=True
        )

    # ====================================
    # AI ASSISTANT TAB
    # ====================================

    with tab4:

        st.header("🤖 BizMind AI Assistant")

        st.markdown("""
### Example Questions

- What is total revenue?
- Which region has highest revenue?
- Which product is the best product?
- How many units were sold?
- Predict future sales
""")

        user_query = st.text_input(
            "Ask a question"
        )

        if user_query:

            response = process_query(
                user_query,
                total_revenue,
                total_quantity,
                top_product,
                highest_region,
                predictions
            )

            with st.chat_message("assistant"):
                st.write(response)

        else:

            with st.chat_message("assistant"):
                st.write(
                    "Ask me about revenue, products, regions or forecasts."
                )

    # ====================================
    # REPORTS TAB
    # ====================================

    with tab5:

        st.header("📄 Business Intelligence Report")

        st.text_area(
            "Generated Report",
            report_text,
            height=450
        )

        st.download_button(
            label="📥 Download Report",
            data=report_text,
            file_name="business_report.txt",
            mime="text/plain"
        )

else:

    st.info(
        "Upload a CSV or Excel dataset to begin analysis."
    )
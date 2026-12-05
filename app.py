import streamlit as st
import pandas as pd
from database import run_query
import queries as q
from utils import format_currency, plot_line_chart, plot_bar_chart, plot_pie_chart

# Page Configuration
st.set_page_config(page_title="Cart2Insights E-Commerce Dashboard", page_icon="🛒", layout="wide")

st.title("🛒 Cart2Insights — E-Commerce Analytics Dashboard")
st.markdown("End-to-End Business Intelligence, SQL Analytics & Statistical Insights")

# Sidebar Navigation & Filters
st.sidebar.header("📌 Dashboard Sections")
section = st.sidebar.radio(
    "Navigate to:",
    [
        "1. Business Overview",
        "2. Sales Analysis",
        "3. Customer Analysis",
        "4. Seller & Product Analysis",
        "5. Delivery & Customer Experience",
        "6. Statistical & Business Insights"
    ]
)

# Cache data loading for fast performance
@st.cache_data
def load_data(query):
    return run_query(query)

# ==============================================================================
# 1. BUSINESS OVERVIEW
# ==============================================================================
if section == "1. Business Overview":
    st.header("📊 1. Business Overview (KPIs)")
    kpi_df = load_data(q.KPI_QUERY)
    
    col1, col2, col3 = st.columns(3)
    col4, col5, col6 = st.columns(3)
    
    col1.metric("💰 Total Revenue", format_currency(kpi_df['total_revenue'][0]))
    col2.metric("📦 Total Orders", f"{kpi_df['total_orders'][0]:,}")
    col3.metric("👥 Total Customers", f"{kpi_df['total_customers'][0]:,}")
    
    col4.metric("🏪 Total Sellers", f"{kpi_df['total_sellers'][0]:,}")
    col5.metric("💳 Avg Order Value", f"${kpi_df['avg_order_value'][0]:,.2f}")
    col6.metric("⭐ Avg Review Score", f"{kpi_df['avg_review_score'][0]} / 5.0")

    st.divider()
    st.subheader("📈 Monthly Revenue Trend")
    monthly_df = load_data(q.MONTHLY_SALES_QUERY)
    st.plotly_chart(plot_line_chart(monthly_df, "order_month", "monthly_revenue", "Monthly Revenue Growth"), use_container_width=True)

# ==============================================================================
# 2. SALES ANALYSIS
# ==============================================================================
elif section == "2. Sales Analysis":
    st.header("📈 2. Sales & Revenue Analysis")
    
    col1, col2 = st.columns(2)
    with col1:
        cat_df = load_data(q.TOP_CATEGORIES_QUERY)
        st.plotly_chart(plot_bar_chart(cat_df, "total_revenue", "category_name", "Top 10 Categories by Revenue", orientation='h'), use_container_width=True)
    
    with col2:
        state_df = load_data(q.STATE_SALES_QUERY)
        st.plotly_chart(plot_bar_chart(state_df, "customer_state", "total_sales", "Top 10 States by Sales"), use_container_width=True)

    st.subheader("📋 Category Performance Data")
    st.dataframe(cat_df, use_container_width=True)

# ==============================================================================
# 3. CUSTOMER ANALYSIS
# ==============================================================================
elif section == "3. Customer Analysis":
    st.header("👥 3. Customer Segmentation & Behavior")
    
    cust_type_df = load_data(q.CUSTOMER_TYPE_QUERY)
    col1, col2 = st.columns([1, 1])
    
    with col1:
        st.plotly_chart(plot_pie_chart(cust_type_df, "customer_type", "customer_count", "New vs Repeat Customers"), use_container_width=True)
    with col2:
        st.subheader("Customer Breakdown")
        st.dataframe(cust_type_df, use_container_width=True)
        st.info("💡 *Insight:* Over 96% of customers are one-time buyers. Launching loyalty discounts can boost repeat orders.")

# ==============================================================================
# 4. SELLER & PRODUCT ANALYSIS
# ==============================================================================
elif section == "4. Seller & Product Analysis":
    st.header("🏪 4. Top Performing Sellers & Products")
    
    sellers_df = load_data(q.TOP_SELLERS_QUERY)
    st.plotly_chart(plot_bar_chart(sellers_df, "seller_id", "seller_revenue", "Top 10 Sellers by Revenue"), use_container_width=True)
    
    st.subheader("🏆 Top 10 Sellers Leaderboard (SQL Window Function Rank)")
    st.dataframe(sellers_df, use_container_width=True)

# ==============================================================================
# 5. DELIVERY & CUSTOMER EXPERIENCE
# ==============================================================================
elif section == "5. Delivery & Customer Experience":
    st.header("🚚 5. Delivery Performance & Customer Satisfaction")
    
    del_df = load_data(q.DELIVERY_ANALYSIS_QUERY)
    rev_df = load_data(q.REVIEW_DIST_QUERY)
    
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart(plot_bar_chart(del_df, "delivery_status", "avg_review_score", "Avg Review Score: On-Time vs Delayed", color_col="delivery_status"), use_container_width=True)
    with col2:
        st.plotly_chart(plot_bar_chart(rev_df, "review_score", "total_reviews", "Customer Review Score Distribution (1 to 5)"), use_container_width=True)
        
    st.dataframe(del_df, use_container_width=True)

# ==============================================================================
# 6. STATISTICAL & BUSINESS INSIGHTS (STEP 9 & STEP 11)
# ==============================================================================
elif section == "6. Statistical & Business Insights":
    st.header("🔬 6. Hypothesis Testing & Key Business Insights")
    
    st.subheader("1️⃣ Hypothesis Testing Summary (Step 9)")
    stats_data = pd.DataFrame({
        "Test": ["Two-Sample T-Test", "One-Way ANOVA", "Chi-Square Test"],
        "Variables": ["Delivery Status vs Review Score", "Product Category vs Order Value", "Payment Method vs Order Status"],
        "Statistic": ["T = 89.55", "F = 145.19", "Chi2 = 677.08"],
        "P-Value": ["< 0.0001", "< 0.0001", "< 0.0001"],
        "Conclusion": ["Significant Impact (Reject H0)", "Significant Difference (Reject H0)", "Strong Association (Reject H0)"]
    })
    st.table(stats_data)

    st.subheader("2️⃣ Actionable Business Recommendations (Step 11)")
    st.success("*1. Logistics Optimization:* Delayed deliveries drop average customer ratings sharply (from ~4.29 to ~2.57). Optimizing shipping partners in remote states will directly improve customer retention.")
    st.info("*2. Customer Retention Program:* Since most buyers purchase only once, introducing personalized email coupons for a second purchase can significantly increase Customer Lifetime Value (CLV).")
    st.warning("*3. Category-Focused Marketing:* Top categories like Health & Beauty, Watches & Gifts, and Bed Bath Table drive maximum revenue—prioritizing inventory and ads here maximizes ROI.")
import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
import os

st.set_page_config(page_title="Vexon Sales Analysis", layout="wide")

st.title("Vexon – Customer Sales Data Analysis")
st.markdown("Interactive dashboard powered by synthetic sales data.")

# Load Data
@st.cache_data
def load_data():
    base_dir = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    path = os.path.join(base_dir, 'data', 'cleaned_data.csv')
    df = pd.read_csv(path)
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    return df

try:
    df = load_data()
except FileNotFoundError:
    st.error("Data file not found. Please run the ETL Pipeline first (`python scripts/etl_pipeline.py`).")
    st.stop()

# Sidebar Filters
st.sidebar.header("Filters")
regions = df['Region'].unique().tolist()
selected_regions = st.sidebar.multiselect("Select Regions", regions, default=regions)

categories = df['Category'].unique().tolist()
selected_categories = st.sidebar.multiselect("Select Categories", categories, default=categories)

# Apply Filters
filtered_df = df[
    (df['Region'].isin(selected_regions)) & 
    (df['Category'].isin(selected_categories))
]

# Quick KPIs
st.header("Executive Overview")
col1, col2, col3, col4 = st.columns(4)
col1.metric("Total Revenue", f"${filtered_df['Revenue'].sum():,.2f}")
col2.metric("Total Orders", f"{filtered_df['Order_ID'].nunique():,}")
col3.metric("Total Customers", f"{filtered_df['Customer_ID'].nunique():,}")
avg_order = filtered_df['Revenue'].sum() / filtered_df['Order_ID'].nunique() if not filtered_df.empty else 0
col4.metric("Avg Order Value", f"${avg_order:,.2f}")

st.divider()

# Charts
st.header("Visualizations")
col_chart1, col_chart2 = st.columns(2)

with col_chart1:
    st.subheader("Revenue by Category")
    if not filtered_df.empty:
        cat_rev = filtered_df.groupby('Category')['Revenue'].sum().reset_index().sort_values(by='Revenue', ascending=False)
        fig, ax = plt.subplots(figsize=(6,4))
        sns.barplot(data=cat_rev, x='Revenue', y='Category', palette='viridis', ax=ax)
        ax.set_xlabel("Revenue ($)")
        st.pyplot(fig)
    else:
        st.write("No data available for the selected filters.")

with col_chart2:
    st.subheader("Sales Volume Over Time")
    if not filtered_df.empty:
        filtered_df['Month'] = filtered_df['Order_Date'].dt.to_period('M').astype(str)
        monthly_orders = filtered_df.groupby('Month')['Order_ID'].nunique().reset_index()
        fig2, ax2 = plt.subplots(figsize=(6,4))
        sns.lineplot(data=monthly_orders, x='Month', y='Order_ID', marker='o', ax=ax2)
        ax2.tick_params(axis='x', rotation=45)
        ax2.set_ylabel("Number of Orders")
        st.pyplot(fig2)
    else:
        st.write("No data available for the selected filters.")

st.divider()

st.header("Data Preview")
st.dataframe(filtered_df.head(100))
st.markdown("*Showing up to Top 100 rows based on current filters.*")

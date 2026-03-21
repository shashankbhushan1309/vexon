# Tableau Dashboard Plan: Vexon Sales Analysis

## 1. Executive Sales Overview Dashboard
**Purpose**: High-level, quick-glance metrics for executives to assess the overall health of the business.
**Visualizations**:
- **KPI Cards**: Total Revenue, Total Orders, Average Order Value, Total Customers.
- **Line Chart**: Monthly Revenue Trend with YoY (Year-over-Year) growth comparison.
- **Bar Chart**: Top 10 Products by Revenue.
**Filters**:
- Date Range (Slider)
- Region (Dropdown)
- Category (Checkboxes)

## 2. Customer Segmentation (RFM) Dashboard
**Purpose**: Understand customer behavior and identify high-value vs. at-risk demographics.
**Visualizations**:
- **Scatter Plot**: Recency (X-axis) vs. Monetary Value (Y-axis), colored by Customer Segment (Champions, Loyal Customers, At Risk, Lost).
- **Tree Map**: Total Revenue breakdown by Segment.
- **Histogram**: Customer Purchase Frequency (Number of distinct orders per customer).
**Filters**:
- Segment Selection
- Region

## 3. Regional Sales Performance Map
**Purpose**: Geo-spatial analysis of sales performance.
**Visualizations**:
- **Filled Map (Choropleth)**: Global/Regional map colored by Total Revenue (darker = higher revenue).
- **Stacked Bar Chart**: Revenue Contribution by Category per Region.
**Filters**:
- Date Range
- Category

## 4. Product & Category Performance Dashboard
**Purpose**: Deep-dive into product specifics to guide inventory and marketing.
**Visualizations**:
- **Horizontal Bar Chart**: Best vs. Worst Performing Products (Top 10 and Bottom 10).
- **Pie / Donut Chart**: Revenue Share by Category.
- **Heatmap**: Sales by Product Category vs. Month (to detect seasonality at a category level).
**Filters**:
- Region
- Date Range

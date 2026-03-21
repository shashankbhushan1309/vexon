import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
import os

# Define paths
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'cleaned_data.csv')
CHARTS_DIR = os.path.join(BASE_DIR, 'outputs', 'charts')
os.makedirs(CHARTS_DIR, exist_ok=True)

# Set plotting style
sns.set_theme(style="whitegrid")
plt.rcParams['figure.figsize'] = (10, 6)

def load_data():
    df = pd.read_csv(DATA_PATH)
    df['Order_Date'] = pd.to_datetime(df['Order_Date'])
    df['YearMonth'] = df['Order_Date'].dt.to_period('M').dt.to_timestamp()
    return df

def perform_eda(df):
    print("--- Exploratory Data Analysis ---")
    
    # 1. Monthly Revenue Trend
    print("Generating Monthly Revenue Trend...")
    monthly_revenue = df.groupby('YearMonth')['Revenue'].sum().reset_index()
    plt.figure()
    sns.lineplot(data=monthly_revenue, x='YearMonth', y='Revenue', marker='o')
    plt.title('Monthly Revenue Trend (2022-2023)')
    plt.xlabel('Date')
    plt.ylabel('Revenue ($)')
    plt.xticks(rotation=45)
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, 'monthly_revenue_trend.png'))
    plt.close()
    
    # 2. Top Products and Categories
    print("Generating Top Categories by Revenue...")
    cat_revenue = df.groupby('Category')['Revenue'].sum().sort_values(ascending=False).reset_index()
    plt.figure()
    sns.barplot(data=cat_revenue, x='Category', y='Revenue', hue='Category', palette='viridis', dodge=False, legend=False)
    plt.title('Total Revenue by Category')
    plt.xlabel('Category')
    plt.ylabel('Revenue ($)')
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, 'revenue_by_category.png'))
    plt.close()
    
    # 3. Region-wise Sales Distribution
    print("Generating Region-wise Sales Distribution...")
    region_sales = df.groupby('Region')['Revenue'].sum().reset_index()
    plt.figure()
    plt.pie(region_sales['Revenue'], labels=region_sales['Region'], autopct='%1.1f%%', colors=sns.color_palette('pastel'))
    plt.title('Revenue Distribution by Region')
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, 'region_sales_distribution.png'))
    plt.close()
    
    # 4. Customer Purchase Frequency
    print("Generating Customer Purchase Frequency...")
    customer_freq = df.groupby('Customer_ID')['Order_ID'].nunique().reset_index()
    plt.figure()
    sns.histplot(customer_freq['Order_ID'], bins=20, kde=True, color='purple')
    plt.title('Customer Purchase Frequency Distribution')
    plt.xlabel('Number of Orders per Customer')
    plt.ylabel('Count of Customers')
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, 'customer_purchase_frequency.png'))
    plt.close()

def perform_advanced_analysis(df):
    print("--- Advanced Analysis (RFM & Clustering) ---")
    
    # Calculate RFM metrics
    max_date = df['Order_Date'].max()
    rfm = df.groupby('Customer_ID').agg({
        'Order_Date': lambda x: (max_date - x.max()).days,
        'Order_ID': 'nunique',
        'Revenue': 'sum'
    }).reset_index()
    
    rfm.rename(columns={
        'Order_Date': 'Recency',
        'Order_ID': 'Frequency',
        'Revenue': 'Monetary'
    }, inplace=True)
    
    # RFM Scoring (1=Worst, 4=Best)
    rfm['R_Score'] = pd.qcut(rfm['Recency'], 4, labels=[4, 3, 2, 1])
    rfm['F_Score'] = pd.qcut(rfm['Frequency'].rank(method='first'), 4, labels=[1, 2, 3, 4])
    rfm['M_Score'] = pd.qcut(rfm['Monetary'], 4, labels=[1, 2, 3, 4])
    rfm['RFM_Segment'] = rfm['R_Score'].astype(str) + rfm['F_Score'].astype(str) + rfm['M_Score'].astype(str)
    
    print("Performing K-Means Clustering on RFM...")
    # Scale data for clustering
    scaler = StandardScaler()
    rfm_scaled = scaler.fit_transform(rfm[['Recency', 'Frequency', 'Monetary']])
    
    # K-Means Clustering (K=4)
    kmeans = KMeans(n_clusters=4, random_state=42, n_init=10)
    rfm['Cluster'] = kmeans.fit_predict(rfm_scaled)
    
    # Assign cluster labels based on Monetary value
    cluster_means = rfm.groupby('Cluster').mean(numeric_only=True)['Monetary']
    sorted_clusters = cluster_means.sort_values().index
    cluster_mapping = {
        sorted_clusters[0]: 'Lost / Low Value',
        sorted_clusters[1]: 'At Risk',
        sorted_clusters[2]: 'Loyal Customers',
        sorted_clusters[3]: 'Champions'
    }
    rfm['Customer_Segment'] = rfm['Cluster'].map(cluster_mapping)
    
    plt.figure()
    sns.scatterplot(data=rfm, x='Recency', y='Monetary', hue='Customer_Segment', palette='Set1', alpha=0.6)
    plt.title('Customer Segments: Recency vs Monetary')
    plt.tight_layout()
    plt.savefig(os.path.join(CHARTS_DIR, 'rfm_clusters.png'))
    plt.close()
    
    print("Saving RFM Data...")
    rfm.to_csv(os.path.join(BASE_DIR, 'data', 'rfm_analysis.csv'), index=False)
    
    return rfm

if __name__ == "__main__":
    print("Starting Analysis...")
    df = load_data()
    perform_eda(df)
    rfm_df = perform_advanced_analysis(df)
    print("Analysis Finished. Visualizations saved to outputs/charts/.")

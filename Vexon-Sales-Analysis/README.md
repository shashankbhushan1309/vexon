# Vexon – Customer Sales Data Analysis

This repository contains a full end-to-end data analysis project simulating a real-world B2B/B2C tech and goods company named **Vexon**. It explores 50,000+ synthesized sales records to derive actionable business insights, uncover seasonal trends, and dynamically visualize customer behavior.

## Project Structure

```
Vexon-Sales-Analysis/
│
├── data/                       # Contains raw and cleaned datasets (generated via pipeline)
│   ├── raw_data.csv            
│   ├── cleaned_data.csv
│   └── rfm_analysis.csv
│
├── notebooks/                  # Interactive Jupyter notebooks for step-by-step EDA
│   └── eda.ipynb
│
├── scripts/                    # Python automation scripts
│   ├── etl_pipeline.py         # Extracts/generates data, transforms, and loads it to /data/
│   ├── analysis.py             # Generates EDA plots, performs RFM / K-Means Clustering
│   └── create_notebook.py      # Utility script
│
├── sql/                        # SQL queries for key business metrics
│   └── queries.sql
│
├── tableau/                    # Contains layout and implementation plan for BI tools
│   └── dashboard_description.md
│
├── outputs/                    # Output visual assets and textual reports
│   ├── charts/                 
│   └── reports/                
│       └── business_insights.md
│
├── app/                        # Interactive web application
│   └── streamlit_app.py
│
├── README.md                   # Project documentation
└── requirements.txt            # Python dependencies
```

## Tech Stack
- **Python**: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`
- **Dashboards**: `Streamlit`, Tableau (Planning phase)
- **Analytics Methods**: ETL Pipelines, RFM Segmentation, K-Means Clustering, SQL Querying.

## Data Description
The data generator in the ETL pipeline synthesizes over 50,000 randomized sales lines across Electronics, Clothing, Home & Kitchen, Sports, and Books, factoring in realistic seasonality (higher sales in Q4) and proportional regional distributions (North America, Europe, Asia, South America, Australia).

### Features
`Order_ID`, `Customer_ID`, `Product`, `Category`, `Quantity`, `Price`, `Revenue`, `Order_Date`, `Region`, `Payment_Method`.

## Key Business Insights Derived
1. **Electronics Dominance**: Consistently drives the highest top-line revenue due to higher Average Order Value.
2. **Q4 Peak Seasonality**: A disproportionate percentage of high-value transactions occur in the final quarter of the year.
3. **RFM Segmentation**: Identified "Champion" customers driving the majority of profits vs. "At Risk" customers who need targeted re-engagement campaigns.

Read the full report in `outputs/reports/business_insights.md`.

## How to Run

1. **Clone the repository and CD into it**:
```bash
cd Vexon-Sales-Analysis
```

2. **Install requirements**:
```bash
pip install -r requirements.txt
```

3. **Run the ETL Pipeline**:
Generates the 50,000 records, cleans them, engineers missing values and features, and saves the final outputs to `data/`.
```bash
python scripts/etl_pipeline.py
```

4. **Run Analysis & Generate Charts**:
Runs clustering ML models and spits out charts to `outputs/charts/`.
```bash
python scripts/analysis.py
```

5. **Start the Interactive Dashboard**:
Spin up the local Streamlit dashboard to interactively filter and view data.
```bash
streamlit run app/streamlit_app.py
```

## Screenshots
*(Add your generated Tableau or Streamlit dashboard screenshots here!)*
![Sample Revenue Trend](outputs/charts/monthly_revenue_trend.png)

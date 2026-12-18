
# Customer Intelligence & Revenue Optimization Platform

An interactive customer and retail analytics project built with Python, Pandas, and Streamlit using the Online Retail II dataset.

## Project Overview

This project explores retail performance and customer purchasing behavior. It brings together business KPI reporting, customer analysis, customer value estimates, and product recommendations in a multi-page dashboard.

## Dashboard Features

- **Business Overview:** Revenue, orders, identified customers, average order value, monthly revenue trend, customer segments, and top products.
- **Data Analysis:** Revenue trends, customer segment distribution, purchase recency, spend and frequency distributions, and customer spend versus purchase frequency.
- **Customer Explorer:** Historical customer metrics and estimated revenue for the next six months.
- **Product Recommendations:** Association-rule recommendations with confidence, lift, and support.
- **Model Performance:** Temporal holdout evaluation of the recommendation system compared with a popularity-based baseline.

## Dataset

This project uses the **Online Retail II** dataset. The original Excel dataset is not included in this repository because of its file size.

Dataset source: [UCI Machine Learning Repository — Online Retail II](https://archive.ics.uci.edu/dataset/502/online+retail+ii)

The dashboard uses prepared CSV files stored in `processed/`. Revenue and order totals may include transactions without a customer ID; customer-level analysis uses identified customers only.

## Repository Structure

```text
PR963-MLAI/
├── app.py
├── README.md
├── requirements.txt
├── .gitignore
├── Customer_Lifetime_Value_Prediction.ipynb
├── FFD dataupload and cleanup.ipynb
├── Personalized Product Recommendation System.ipynb
├── Recommendation Evaluation & Improvement.ipynb
└── processed/
    ├── business_kpis.csv
    ├── customer_app_data.csv
    ├── monthly_revenue_summary.csv
    ├── personalized_product_recommendations.csv
    ├── recommendation_evaluation_summary.csv
    └── top_retail_products_summary.csv
```

## Run the Dashboard Locally

1. Download or clone this repository.
2. Open a terminal in the repository folder.
3. Install the required packages:

   ```bash
   pip install -r requirements.txt
   ```

4. Start the app:

   ```bash
   streamlit run app.py
   ```

Keep the six required CSV files inside `processed/` so the app can load them.

## Notes and Limitations

- Prototype recommendations displayed in the dashboard were generated using rules mined from the full dataset. The Model Performance page reports a separate temporal holdout evaluation.
- Predicted customer revenue is a model estimate, not a guarantee of future spend.
- Recommendation quality is promising but remains modest, as reflected in the evaluation metrics.

## Project Purpose

This project is intended as a portfolio demonstration of retail analytics, customer intelligence, machine learning, and dashboard development.

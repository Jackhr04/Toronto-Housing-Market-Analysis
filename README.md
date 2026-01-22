# Toronto Housing Market Statistical Analysis

## Overview
This project analyzes Toronto’s rental housing market using Python and Excel to identify pricing trends, assess investment risk, and detect market outliers. The goal is to transform raw rental datasets into actionable insights through data cleaning, statistical analysis, and visualization.

## Key Features
- **Data Cleaning & Preprocessing:** Automated cleaning of raw datasets using Python (Pandas, NumPy), handling missing values, duplicates, and outliers.
- **Statistical Analysis:** Computed summary statistics, correlations, and trend analysis to identify patterns in rental pricing.
- **Outlier Detection:** Applied z-score method to detect unusual rental prices and assess investment risk.
- **Visualization:** Created histograms, scatter plots, and bar charts to communicate insights clearly.
- **Pipeline Automation:** Optional Python script to run the data cleaning workflow end-to-end.

## Tools & Technologies
- Python (Pandas, NumPy, Matplotlib, Seaborn)
- Microsoft Excel (Advanced: Pivot Tables, VLOOKUP)
- Jupyter Notebooks
- SQL for relational data handling

## Project Structure
Toronto-Housing-Market-Analysis/
├── data/
│ ├── raw_sample.csv # raw dataset
│ └── cleaned_sample.csv # cleaned dataset
├── notebooks/
│ ├── 1_data_cleaning.ipynb
│ ├── 2_analysis.ipynb
│ └── 3_visualization.ipynb
├── scripts/
│ └── data_pipeline.py
├── requirements.txt
└── README.md
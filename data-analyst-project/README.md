# Sales Data Analysis Project

A comprehensive data analyst portfolio project demonstrating skills in data cleaning, exploratory data analysis (EDA), visualization, and insights generation using Python.

## Project Overview
This project analyzes a synthetic retail sales dataset to uncover trends in sales performance across regions and categories, profit distributions, and temporal patterns.

## Dataset
- **File**: `data/sales_data.csv`
- **Records**: 1,000 synthetic orders
- **Columns**: Order_ID, Order_Date, Customer_ID, Region, Category, Sales, Quantity, Profit
- Data spans from 2023 onwards.

## Key Features
- Data loading and cleaning
- Exploratory Data Analysis (EDA)
- Aggregations and summaries
- Multiple visualizations (bar plots, histograms)
- Reproducible analysis with Python scripts

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn

## How to Run

1. Clone the repository:
   ```bash
   git clone https://github.com/YOUR_USERNAME/data-analyst-project.git
   cd data-analyst-project
   ```

2. Install dependencies (if needed):
   ```bash
   pip install pandas matplotlib seaborn
   ```

3. Generate data (already included, but to regenerate):
   ```bash
   python generate_data.py
   ```

4. Run the analysis:
   ```bash
   cd src
   python analyze_sales.py
   ```

## Results & Insights
- Visualizations are saved in the `visualizations/` folder.
- Sample insights:
  - Highest sales regions and categories identified.
  - Profit distribution shows typical retail margins.

## Folder Structure
```
data-analyst-project/
├── README.md
├── data/
│   └── sales_data.csv
├── src/
│   └── analyze_sales.py
├── visualizations/
│   ├── sales_by_region.png
│   ├── sales_by_category.png
│   └── profit_distribution.png
├── reports/ (for future reports)
└── generate_data.py
```

## Future Enhancements
- Add interactive dashboard with Plotly or Streamlit
- Include predictive modeling (e.g., sales forecasting)
- SQL integration for data querying

---

*Perfect for showcasing data analyst skills on GitHub!*
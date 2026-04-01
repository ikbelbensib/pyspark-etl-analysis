# PySpark ETL Analysis

A data analysis pipeline built with Apache PySpark to process and analyze sales data.

## 🚀 Tech Stack
- Python 3.x
- Apache PySpark 4.1.1
- Jupyter Notebook
- Matplotlib / Pandas

## 📊 Analysis Performed
- Schema inference and data loading
- Revenue calculation per order (`quantity × unit_price`)
- Sales aggregation by country and category
- Filtering by order status
- Data visualization with Matplotlib

## 📁 Project Structure
```
pyspark-etl-analysis/
├── data/
│   └── sales_data.csv
├── etl_analysis.ipynb
└── README.md
```

## ⚙️ How to Run
```bash
# Install dependencies
pip install pyspark jupyter pandas matplotlib

# Launch notebook
jupyter notebook etl_analysis.ipynb
```

## 📈 Key Insights
- 🇫🇷 France leads in total revenue: **4,690€**
- 💻 Electronics dominates by category: **~5,800€**
- ✅ 10 out of 15 orders completed successfully
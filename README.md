# Sales Data Analysis

A Python-based Sales Data Analysis application using NumPy, Pandas, Matplotlib, and Seaborn to clean, process, analyze, and visualize sales data. Includes REST API integration, JSON processing, automated chart generation, and report creation.

## Features

- Load sales data from CSV
- Clean and normalize the dataset (dates, numeric types, duplicates)
- Compute revenue, profit, orders, and quantity metrics
- Analyze revenue by product, city, category, and month
- Generate charts automatically (product, city, monthly revenue)
- Fetch external API data and process JSON
- Produce a text summary report

## Requirements

```
pip install -r requirements.txt
```

## Usage

```bash
python -m src.main
```

Outputs are written to the `output/` directory:
- `cleaned_sales.csv`
- `product_sales.png`, `city_sales.png`, `monthly_sales.png`
- `sales_report.txt`

## Project Structure

```
Salesdataanalysis/
├── data/
│   └── sales.csv
├── src/
│   ├── main.py
│   ├── data_loader.py
│   ├── data_cleaning.py
│   ├── analysis.py
│   ├── visualization.py
│   ├── api_handler.py
│   └── report.py
└── requirements.txt
```

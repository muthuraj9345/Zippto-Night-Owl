# Zippto Night Owl – Food Delivery Business Analytics

A Streamlit BI dashboard for food-delivery orders, city performance, delivery delays, demand patterns and business reporting.

## Features
- Interactive city and date filters
- KPI cards and Plotly visualisations
- City, store, rider, monthly and hourly analysis
- Delivery performance and business recommendations
- Downloadable reports
- Optional local Ollama chatbot

## Run on Windows
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

## Data required
Place these cleaned CSV files in `data/`:
- `cleaned_transactions.csv`
- `cleaned_delivered_orders.csv`

Large transaction CSVs (over GitHub's recommended 50 MB limit) are excluded from this initial source upload. The repository will include a data README explaining where to place them.

## Optional AI assistant
Install Ollama, then run:
```powershell
ollama pull qwen2.5:3b
ollama serve
```

## Tech stack
Python, Streamlit, Pandas, Plotly, Ollama.
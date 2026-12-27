# Zippto Night Owl 🌙
## Food Delivery Business Analytics Dashboard

Zippto Night Owl is a Streamlit BI dashboard for analysing food-delivery transactions, city performance, delivery delays, demand patterns, stores and riders.

### Dashboard features
- Interactive city and date filters
- KPI cards and Plotly charts
- City, store, rider, monthly and hourly performance analysis
- Delivery-time and delay analysis
- Business insights and recommendations
- Downloadable business report
- Python analytics Q&A and optional local Ollama chatbot

### Technology
Python · Streamlit · Pandas · Plotly · Ollama (optional)

### Project structure
```text
Zippto-Night-Owl/
├── app.py
├── requirements.txt
├── data/
│   ├── README.md
│   ├── cost_sheet.json
│   └── cost_rider_by_hour.csv
├── reports/
│   ├── README.md
│   ├── cleaning_report.json
│   └── questions.md
├── scripts/
│   └── clean_dataset.py
└── src/
    ├── __init__.py
    └── ai_chatbot.py
```

### Run on Windows
Open PowerShell in the project folder:
```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
streamlit run app.py
```

### Dataset setup
The dashboard requires two cleaned data files inside `data/`:
- `cleaned_transactions.csv`
- `cleaned_delivered_orders.csv`

These large CSV files are not committed because they exceed GitHub's normal 50 MB file recommendation/limit for individual files. Copy the cleaned CSVs from your local project into `data/` before starting the dashboard.

Other supporting dataset files can also be placed in `data/`. See `data/README.md`.

### Rebuild cleaned datasets
The source-data ZIP must contain `orders.csv`, `customers.csv`, `stores.csv`, `riders.csv`, `experiment_assignment.csv`, `cost_rider_by_hour.csv` and `cost_sheet.json`.
```powershell
python scripts/clean_dataset.py path\to\source.zip
```
The script writes cleaned files and a cleaning report into `zippto_cleaned_dataset/`. Copy the resulting cleaned CSVs into this repository's `data/` folder.

### Optional local AI assistant
Install Ollama and pull the model:
```powershell
ollama pull qwen2.5:3b
ollama serve
```
The dashboard's non-LLM analytics features work without Ollama.

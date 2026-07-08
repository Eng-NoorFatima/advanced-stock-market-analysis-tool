# Advanced Stock Market Analysis Tool

A Python-based stock market data analysis application with a PyQt6 GUI. Import OHLCV data from CSV files, store it in QuestDB, compute returns and technical descriptors, and export reports to Excel.

## Features

- **GUI data import** — Load stock data from CSV files via a simple desktop interface
- **Database storage** — Persist market data in QuestDB using SQLAlchemy
- **Returns calculation** — Compute simple and log returns from closing prices
- **Technical descriptors** — Add metrics such as simple moving averages (SMA)
- **Regime detection** — Framework for classifying market regimes (bull/bear)
- **Excel reporting** — Export analysis results to `.xlsx` files

## Tech Stack

| Component | Technology |
|-----------|------------|
| GUI | PyQt6 |
| Data processing | pandas, numpy |
| Database | QuestDB (PostgreSQL wire protocol) |
| ORM / DB access | SQLAlchemy, psycopg2-binary |
| Reports | openpyxl |

## Project Structure

```
stock_market_analysis_tool/
├── analysis/
│   ├── descriptors.py        # Technical indicators (e.g. SMA)
│   ├── regime_detection.py   # Market regime classification
│   └── transformation.py     # Returns and log-returns
├── data/
│   └── sample_data.csv       # Example CSV input
├── database/
│   ├── database_setup.py     # QuestDB connection and table creation
│   └── data_ingestion.py     # CSV processing and DB insertion
├── gui/
│   └── main.py               # PyQt6 desktop application
├── reports/
│   └── report_generation.py  # Excel export utilities
└── requirements.txt
```

## Prerequisites

- **Python 3.9+**
- **QuestDB** — [Download and install QuestDB](https://questdb.io/docs/get-started/)
  - Default connection: `postgresql://admin:quest@localhost:8812/qdb`
  - Ensure QuestDB is running before importing data or querying the database

## Installation

1. **Clone the repository**

   ```bash
   git clone https://github.com/Eng-NoorFatima/advanced-stock-market-analysis-tool.git
   cd advanced-stock-market-analysis-tool/stock_market_analysis_tool
   ```

2. **Create and activate a virtual environment**

   ```powershell
   # Windows
   python -m venv venv
   .\venv\Scripts\activate
   ```

   ```bash
   # macOS / Linux
   python3 -m venv venv
   source venv/bin/activate
   ```

3. **Install dependencies**

   ```bash
   pip install -r requirements.txt
   ```

## Database Setup

1. Start QuestDB (default ports: `8812` for PostgreSQL wire, `9000` for web console).

2. Create the `stocks` table:

   ```bash
   python database/database_setup.py
   ```

   This creates a table with the following schema:

   | Column | Type |
   |--------|------|
   | symbol | SYMBOL |
   | time | TIMESTAMP |
   | open | DOUBLE |
   | high | DOUBLE |
   | low | DOUBLE |
   | close | DOUBLE |
   | volume | LONG |

## Usage

### Run the GUI

From the `stock_market_analysis_tool` directory:

```bash
python gui/main.py
```

1. Click **Import CSV**
2. Select a CSV file with OHLCV data
3. The app calculates returns and inserts the data into QuestDB

### Import data from the command line

```python
from database.data_ingestion import process_csv

process_csv("data/sample_data.csv")
```

### Apply analysis transformations

```python
import pandas as pd
from analysis.transformation import calculate_returns
from analysis.descriptors import add_descriptors
from analysis.regime_detection import analyze_regime

df = pd.read_csv("data/sample_data.csv")
df = calculate_returns(df)
df = add_descriptors(df)
df = analyze_regime(df)
```

### Export a report to Excel

```python
import pandas as pd
from database.database_setup import create_database_engine
from reports.report_generation import export_to_excel

engine = create_database_engine()
data = pd.read_sql("SELECT * FROM stocks", engine)
export_to_excel(data, "report.xlsx")
```

## CSV Format

Input CSV files should include at least a `close` column for returns calculation. The sample file uses this format:

```csv
symbol,date,open,high,low,close,volume
AAPL,2024-01-01,150,152,149,151,1000000
AAPL,2024-01-02,151,153,150,152,1100000
```

A sample file is provided at `data/sample_data.csv`.

## Configuration

The default QuestDB connection string is:

```
postgresql://admin:quest@localhost:8812/qdb
```

Update this in `database/database_setup.py`, `database/data_ingestion.py`, and `gui/main.py` if your QuestDB instance uses different credentials or a remote host.

## Troubleshooting

| Issue | Solution |
|-------|----------|
| `Database error` on import | Confirm QuestDB is running and reachable on port `8812` |
| `DataFrame must contain a 'close' column` | Ensure your CSV has a `close` column with numeric values |
| PyQt window does not open | Verify PyQt6 is installed: `pip install pyqt6` |
| Module not found | Activate the virtual environment and run commands from `stock_market_analysis_tool/` |

## License

This project is open source. Add your preferred license file as needed.

## Author

[Eng-NoorFatima](https://github.com/Eng-NoorFatima)

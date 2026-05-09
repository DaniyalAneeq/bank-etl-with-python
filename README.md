# Bank Market Capitalization ETL Pipeline

A Python-based ETL (Extract, Transform, Load) pipeline that extracts data about the world's largest banks by market capitalization from Wikipedia, transforms it with multi-currency conversions, and loads it into both CSV and SQLite database formats.

## Overview

This project demonstrates a complete ETL workflow that:
- **Extracts** bank market capitalization data from a Wikipedia archive page
- **Transforms** the data by converting USD values to multiple currencies (GBP, EUR, INR, PKR)
- **Loads** the processed data into CSV files and a SQLite database
- **Queries** the database to retrieve insights

## Features

- Web scraping using BeautifulSoup4
- Multi-currency conversion based on configurable exchange rates
- Dual output formats (CSV and SQLite database)
- Comprehensive logging with timestamps
- SQL query execution for data analysis
- Error handling throughout the pipeline

## Project Structure

```
first_etl_project/
├── extract/
│   └── extraction.py          # Web scraping and data extraction
├── transform/
│   └── transformation.py      # Currency conversion logic
├── loading/
│   ├── load_to_csv.py        # CSV export functionality
│   └── load_to_db.py         # SQLite database loading
├── queries/
│   └── query.py              # SQL query execution
├── logs/
│   ├── tracking.py           # Logging utility
│   └── code_log.txt          # Execution logs
├── input/
│   └── exchange_rate.csv     # Currency exchange rates
├── output/
│   ├── Largest_banks_data.csv  # Processed data (CSV)
│   └── Banks.db              # SQLite database
└── main.py                   # Main ETL orchestration
```

## Prerequisites

- Python 3.7+
- pip (Python package manager)

## Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd first_etl_project
```

2. Install required dependencies:
```bash
pip install pandas beautifulsoup4 requests
```

## Usage

Run the ETL pipeline:
```bash
python main.py
```

The script will:
1. Extract bank data from the Wikipedia archive
2. Transform market cap values to multiple currencies
3. Save results to `output/Largest_banks_data.csv`
4. Load data into `output/Banks.db` SQLite database
5. Execute sample queries and display results
6. Log all operations to `logs/code_log.txt`

## Data Source

The pipeline extracts data from:
- **URL**: [Wikipedia - List of Largest Banks (Archive)](https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks)
- **Table**: Banks ranked by market capitalization

## Currency Conversions

Exchange rates are configured in `input/exchange_rate.csv`:
- **GBP** (British Pound): 0.8
- **EUR** (Euro): 0.97
- **INR** (Indian Rupee): 85
- **PKR** (Pakistani Rupee): 284

## Output Schema

The processed data includes the following columns:
- `Rank`: Bank ranking by market cap
- `Bank name`: Name of the financial institution
- `Market cap (US$ billion)`: Original market cap in USD
- `MC_GDP_Billion`: Market cap in GBP
- `MC_EUR_Billion`: Market cap in EUR
- `MC_INR_Billion`: Market cap in INR
- `MC_PKR_Billion`: Market cap in PKR

## Sample Queries

The pipeline executes the following queries:
```sql
-- View all bank records
SELECT * FROM Largest_banks

-- Calculate average market cap in GBP
SELECT AVG(MC_GDP_Billion) FROM Largest_banks

-- Get top 5 banks by name
SELECT "Bank name" FROM Largest_banks LIMIT 5
```

## Logging

All ETL operations are logged with timestamps in `logs/code_log.txt`, including:
- Process initiation
- Extraction completion
- Transformation completion
- Data loading status
- Query execution
- Error messages (if any)

## Error Handling

The pipeline includes try-except blocks at each stage to:
- Catch and log errors during extraction, transformation, and loading
- Ensure graceful failure without crashing the entire pipeline
- Provide detailed error messages in the log file

## Technologies Used

- **Python 3**: Core programming language
- **Pandas**: Data manipulation and analysis
- **BeautifulSoup4**: HTML parsing and web scraping
- **Requests**: HTTP library for fetching web pages
- **SQLite3**: Lightweight database for data storage

## Future Enhancements

- Add support for additional currencies
- Implement data validation and quality checks
- Schedule automated runs using cron jobs or task schedulers
- Add unit tests for each module
- Create data visualization dashboards
- Support for real-time data extraction (non-archived sources)

## License

This project is open source and available for educational purposes.

## Author

Data Engineering Project - ETL Pipeline Implementation

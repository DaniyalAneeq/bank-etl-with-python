import sqlite3
from logs.tracking import log_progress
from extract.extraction import extract
from transform.transformation import transform
from loading.load_to_csv import load_to_csv
from loading.load_to_db import load_to_db 
from queries.query import run_query


def main():
    try:
        # variable parameters
        url = 'https://web.archive.org/web/20230908091635/https://en.wikipedia.org/wiki/List_of_largest_banks'
        output_csv_path = './output/Largest_banks_data.csv'
        database_name = './output/Banks.db'
        table_name = 'Largest_banks'
        table_attribs = 'By market capitalization'
        # log function  
        log_progress('Preliminaries complete. Initiating ETL process')

        # etl process
        df = extract(url, table_attribs)
        df = transform(df, './input/exchange_rate.csv')
        load_to_csv(df, output_csv_path)
        with sqlite3.connect(database_name) as conn:
            load_to_db(df, conn, table_name)
            print(run_query('SELECT * FROM Largest_banks', conn))
            print(run_query('SELECT AVG(MC_GDP_Billion) FROM Largest_banks', conn))
            print(run_query('SELECT "Bank name" FROM Largest_banks LIMIT 5', conn))
    except Exception as e:
        log_progress(f"Error: {e}")    
    
if __name__ == '__main__':
    main()
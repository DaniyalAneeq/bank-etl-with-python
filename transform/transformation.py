import pandas as pd
from logs.tracking import log_progress

def transform(df, csv_path):
    """This function accesses the CSV file for exchange rate information, and adds three columns to the data frame, each containing the transformed version of Market Cap column to respective currencies"""
    try:
        exchange_rate = pd.read_csv(csv_path, index_col=0).to_dict()['Rate']
        df['MC_GDP_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['GBP'], 2)
        df['MC_EUR_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['EUR'], 2)
        df['MC_INR_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['INR'], 2)
        df['MC_PKR_Billion'] = round(df['Market cap (US$ billion)'] * exchange_rate['PKR'], 2)
        log_progress('Data transformation complete. Initiating Loading process')
        return df
    except Exception as e:
        log_progress(f"Error During Transformation: {e}")

    


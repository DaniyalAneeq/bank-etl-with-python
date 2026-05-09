from logs.tracking import log_progress 

def load_to_csv(df, output_path):
    """This function saves the final data frame as a CSV file in the provided path. Function returns nothing"""
    try:
        df.to_csv(output_path)
        log_progress('Data saved to CSV file')
    except Exception as e:
        log_progress(f"Error During Loading To CSV: {e}")
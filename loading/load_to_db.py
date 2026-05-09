from logs.tracking import log_progress

def load_to_db(df, sql_connection, table_name):
    """ This function saves the final data frame to a database
    table with the provided name. Function returns nothing."""
    try:
        df.to_sql(table_name, sql_connection, if_exists='replace', index=False)
        log_progress('Data loaded to database as a table, Executing queries\n')
    except Exception as e:
        log_progress(f"Error During Loading to Database: {e}\n")
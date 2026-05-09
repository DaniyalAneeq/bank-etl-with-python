from logs.tracking import log_progress

def run_query(query_statement, sql_connection):
    """ This function runs the query on the database table and
    prints the output on the terminal. Function returns nothing. """
    try:
        cursor = sql_connection.cursor() # This gives you a tool to run commands inside the database.
        cursor.execute(query_statement) # .execute() runs the SQL query that passed in query_statement.
        result = cursor.fetchall() # .fetchall() collects all the rows returned by the query. This grabs all the answers from the database and stores them in result.
        return result   
    except Exception as e:
        log_progress(f"Error Running Queries: {e}")
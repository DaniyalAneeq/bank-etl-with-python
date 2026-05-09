from bs4 import BeautifulSoup
import pandas as pd
import requests
from io import StringIO
from logs.tracking import log_progress

# Extracting the table, pasing into html, using StringIO and pandas to make the data structured and readeable.  
def extract(url, table_attribs):
    """This function aims to extract the required information from the website and save it to a data frame. The function returns the data frame for further processing."""
    try:
        soup = BeautifulSoup(requests.get(url).text, 'html.parser') # This line downloads the website and turns it into something Python can read like a book.
        table = soup.find('span', string=table_attribs).find_next('table') #type: ignore  # This line finds the table we want by looking for a span with the right title, then finding the next table after that.
        df = pd.read_html(StringIO(str(table)))[0]
        # This line converts the HTML table into a neat Pandas DataFrame (like an Excel sheet).
        log_progress('Data extraction complete. Initiating Transformation process')
        return df
    except Exception as e:
        log_progress(f"Error during extraction: {e}")
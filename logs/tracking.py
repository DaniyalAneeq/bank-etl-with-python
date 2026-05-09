
from datetime import datetime

def log_progress(message):
    """This function logs the mentioned message of a given stage of the code execution to a log file. Function return nothing"""
    with open("./logs/code_log.txt", "a") as f:
        f.write(f"{datetime.now()}: {message}\n")
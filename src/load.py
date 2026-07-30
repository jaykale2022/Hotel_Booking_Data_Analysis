import pandas as pd

def load_data(file_path):
    """
    load employee data
    """
    df=pd.read_csv(file_path)
    return df
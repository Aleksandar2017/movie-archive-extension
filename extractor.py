import os

import pandas as pd


def extract_movies_data(file_name):
    """
    Read movie data from a CSV file and return a DataFrame.
    """

    if not os.path.exists(file_name):
        print(f"Error: File '{file_name}' was not found.")
        return None

    movies_data = pd.read_csv(file_name)

    return movies_data
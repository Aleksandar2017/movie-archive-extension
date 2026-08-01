import os


def load_to_xml(movies_data, output_file):
    """
    Save the enriched movie data to an XML file.
    """

    # Create the output directory if it does not exist.
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Save the DataFrame as an XML file.
    movies_data.to_xml(
        output_file,
        index=False,
        root_name="movies",
        row_name="movie"
    )
    

def load_top_movies_to_excel(top_movies, output_file):
    """
    Save the top-rated movies to an Excel file.
    """

    # Create the output directory if it does not exist.
    os.makedirs(os.path.dirname(output_file), exist_ok=True)

    # Save the Top 10 movies without the DataFrame index.
    top_movies.to_excel(
        output_file,
        index=False
    )
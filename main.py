from extractor import extract_movies_data
from transformer import enrich_movies_data
from loader import load_to_xml, load_top_movies_to_excel


def main():
    """
    Run the complete movie archive extension process.
    """

    source_file = "data/movies.csv"
    xml_output_file = "output/movies.xml"
    excel_output_file = "output/top_10_movies.xlsx"
    api_key = "YOUR_API_KEY"# Replace with your actual OMDb API key.

    # Extract movie data from the CSV file.
    movies_data = extract_movies_data(source_file)

    if movies_data is None:
        return

    # Enrich movie data with information from the OMDb API.
    enriched_movies = enrich_movies_data(
        movies_data,
        api_key
    )

    # Save the complete enriched archive to XML.
    load_to_xml(
        enriched_movies,
        xml_output_file
    )

    # Create a copy for IMDb rating processing.
    ratings = enriched_movies.copy()

    # Replace unavailable ratings and convert them to float.
    ratings["imdb_rating"] = (
        ratings["imdb_rating"]
        .replace("N/A", 0)
        .astype(float)
    )

    # Sort movies by IMDb rating and select the first 10.
    top_movies = ratings.sort_values(
        by="imdb_rating",
        ascending=False
    ).head(10)

    # Columns for the final report.
    report_columns = [
        "title",
        "release_year",
        "imdb_rating"
    ]

    # Display the Top 10 movies.
    print("\nTop 10 Movies by IMDb Rating:\n")
    print(
        top_movies[report_columns].to_string(index=False)
    )

    # Save the Top 10 report to Excel.
    load_top_movies_to_excel(
        top_movies[report_columns],
        excel_output_file
    )


if __name__ == "__main__":
    main()
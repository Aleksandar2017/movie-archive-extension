from web_service import get_movie_details


def enrich_movies_data(movies_data, api_key):
    """
    Enrich movie data with IMDb information from the OMDb API.

    Return a new DataFrame containing IMDb rating, actors,
    and IMDb votes for every movie.
    """

    # Create a copy to preserve the original DataFrame.
    enriched_data = movies_data.copy()

    imdb_ratings = []
    actors_list = []
    imdb_votes_list = []

    # Process every movie from the DataFrame.
    for i, movie in enriched_data.iterrows():
        title = movie["title"]
        release_year = movie["release_year"]

        # Request additional movie information from the API.
        movie_details = get_movie_details(
            title=title,
            release_year=release_year,
            api_key=api_key
        )

        # Use default values if the API request was unsuccessful.
        if movie_details is None:
            imdb_ratings.append("N/A")
            actors_list.append("N/A")
            imdb_votes_list.append("N/A")
            continue

        # Store the returned API values.
        imdb_ratings.append(movie_details["imdb_rating"])
        actors_list.append(movie_details["actors"])
        imdb_votes_list.append(movie_details["imdb_votes"])

    # Add the collected values as new DataFrame columns.
    enriched_data["imdb_rating"] = imdb_ratings
    enriched_data["actors"] = actors_list
    enriched_data["imdb_votes"] = imdb_votes_list

    return enriched_data
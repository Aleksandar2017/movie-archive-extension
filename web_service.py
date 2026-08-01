import requests

# Base URL of the OMDb API.
BASE_URL = "https://www.omdbapi.com/"


def get_movie_details(title, release_year, api_key):
    """
    Get movie details from the OMDb API.

    Return selected movie data as a dictionary.
    Return None if the request fails or the movie is not found.
    """

    # Define the query parameters for the API request.
    parameters = {
        "apikey": api_key,
        "t": title,
        "y": release_year
    }

    try:
        # Send a GET request to the OMDb API.
        response = requests.get(
            BASE_URL,
            params=parameters,
            timeout=10
        )

        # Raise an exception for unsuccessful HTTP status codes.
        response.raise_for_status()

        # Parse the JSON response into a Python dictionary.
        movie_data = response.json()

    except requests.exceptions.RequestException as error:
        print(f"Request error for '{title}': {error}")
        return None

    except requests.exceptions.JSONDecodeError:
        print(f"Invalid JSON response for '{title}'.")
        return None

    # Check whether the movie was found.
    if movie_data.get("Response") == "False":
        error_message = movie_data.get("Error", "Movie not found.")
        print(f"API error for '{title}': {error_message}")
        return None

    # Return only the required movie information.
    return {
        "imdb_rating": movie_data.get("imdbRating", "N/A"),
        "actors": movie_data.get("Actors", "N/A"),
        "imdb_votes": movie_data.get("imdbVotes", "N/A")
    }
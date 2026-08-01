import pandas as pd

import transformer


def create_movies_data():
    """
    Create a small DataFrame used by transformer tests.
    """

    return pd.DataFrame(
        {
            "title": ["Titanic", "Invalid Movie"],
            "release_year": [1997, 2020],
            "genre": ["Drama", "Unknown"],
            "director": ["James Cameron", "Unknown"],
            "country": ["USA", "USA"],
            "duration": [194, 100]
        }
    )


def test_enrich_movies_data_adds_api_columns(monkeypatch):
    """
    Verify that API information is added as three new columns.
    """

    def fake_get_movie_details(title, release_year, api_key):
        return {
            "imdb_rating": "7.9",
            "actors": "Actor One, Actor Two",
            "imdb_votes": "1,000"
        }

    monkeypatch.setattr(
        transformer,
        "get_movie_details",
        fake_get_movie_details
    )

    movies_data = create_movies_data()

    result = transformer.enrich_movies_data(
        movies_data,
        api_key="test-key"
    )

    assert len(result) == 2
    assert "imdb_rating" in result.columns
    assert "actors" in result.columns
    assert "imdb_votes" in result.columns
    assert result.loc[0, "imdb_rating"] == "7.9"
    assert result.loc[0, "actors"] == "Actor One, Actor Two"
    assert result.loc[0, "imdb_votes"] == "1,000"


def test_enrich_movies_data_uses_na_for_failed_request(monkeypatch):
    """
    Verify that unsuccessful API requests produce N/A values.
    """

    monkeypatch.setattr(
        transformer,
        "get_movie_details",
        lambda *args, **kwargs: None
    )

    result = transformer.enrich_movies_data(
        create_movies_data(),
        api_key="test-key"
    )

    assert result["imdb_rating"].tolist() == ["N/A", "N/A"]
    assert result["actors"].tolist() == ["N/A", "N/A"]
    assert result["imdb_votes"].tolist() == ["N/A", "N/A"]


def test_enrich_movies_data_does_not_change_original_dataframe(
    monkeypatch
):
    """
    Verify that the original DataFrame remains unchanged.
    """

    monkeypatch.setattr(
        transformer,
        "get_movie_details",
        lambda *args, **kwargs: {
            "imdb_rating": "8.0",
            "actors": "Actor",
            "imdb_votes": "500"
        }
    )

    original_data = create_movies_data()
    original_columns = original_data.columns.tolist()

    transformer.enrich_movies_data(
        original_data,
        api_key="test-key"
    )

    assert original_data.columns.tolist() == original_columns
    assert "imdb_rating" not in original_data.columns

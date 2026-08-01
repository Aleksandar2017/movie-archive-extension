import requests

import web_service


class FakeResponse:
    """
    Simulate a successful HTTP response from the OMDb API.
    """

    def __init__(self, json_data):
        self.json_data = json_data

    def raise_for_status(self):
        pass

    def json(self):
        return self.json_data


def test_get_movie_details_returns_required_fields(monkeypatch):
    """
    Verify that valid API data is converted to the expected dictionary.
    """

    api_response = {
        "Response": "True",
        "imdbRating": "7.9",
        "Actors": "Leonardo DiCaprio, Kate Winslet",
        "imdbVotes": "1,300,000"
    }

    def fake_get(url, params, timeout):
        assert url == web_service.BASE_URL
        assert params["t"] == "Titanic"
        assert params["y"] == 1997
        assert params["apikey"] == "test-key"
        assert timeout == 10

        return FakeResponse(api_response)

    monkeypatch.setattr(web_service.requests, "get", fake_get)

    result = web_service.get_movie_details(
        title="Titanic",
        release_year=1997,
        api_key="test-key"
    )

    assert result == {
        "imdb_rating": "7.9",
        "actors": "Leonardo DiCaprio, Kate Winslet",
        "imdb_votes": "1,300,000"
    }


def test_get_movie_details_returns_none_when_movie_is_not_found(
    monkeypatch,
    capsys
):
    """
    Verify that an OMDb 'Movie not found' response is handled correctly.
    """

    api_response = {
        "Response": "False",
        "Error": "Movie not found!"
    }

    monkeypatch.setattr(
        web_service.requests,
        "get",
        lambda *args, **kwargs: FakeResponse(api_response)
    )

    result = web_service.get_movie_details(
        title="Invalid Movie",
        release_year=2020,
        api_key="test-key"
    )
    captured_output = capsys.readouterr()

    assert result is None
    assert "Movie not found!" in captured_output.out


def test_get_movie_details_handles_request_exception(
    monkeypatch,
    capsys
):
    """
    Verify that a network-related requests exception is handled.
    """

    def fake_get(*args, **kwargs):
        raise requests.exceptions.Timeout("Request timed out.")

    monkeypatch.setattr(web_service.requests, "get", fake_get)

    result = web_service.get_movie_details(
        title="Titanic",
        release_year=1997,
        api_key="test-key"
    )
    captured_output = capsys.readouterr()

    assert result is None
    assert "Request error" in captured_output.out

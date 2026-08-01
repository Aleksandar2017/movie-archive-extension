import pandas as pd

from loader import load_to_xml, load_top_movies_to_excel


def create_enriched_data():
    """
    Create sample enriched movie data for loader tests.
    """

    return pd.DataFrame(
        {
            "title": ["Titanic", "Gladiator"],
            "release_year": [1997, 2000],
            "genre": ["Drama", "Action"],
            "director": ["James Cameron", "Ridley Scott"],
            "country": ["USA", "USA"],
            "duration": [194, 155],
            "imdb_rating": ["7.9", "8.5"],
            "actors": ["Actor A", "Actor B"],
            "imdb_votes": ["1,300,000", "1,700,000"]
        }
    )


def test_load_to_xml_creates_valid_xml_file(tmp_path):
    """
    Verify that the XML file is created with the expected structure.
    """

    output_file = tmp_path / "output" / "movies.xml"

    load_to_xml(
        create_enriched_data(),
        output_file
    )

    assert output_file.exists()

    xml_data = pd.read_xml(output_file)

    assert len(xml_data) == 2
    assert "title" in xml_data.columns
    assert "imdb_rating" in xml_data.columns
    assert xml_data.loc[0, "title"] == "Titanic"


def test_load_top_movies_to_excel_creates_expected_report(tmp_path):
    """
    Verify that the Excel report contains the required columns and rows.
    """

    output_file = tmp_path / "output" / "top_10_movies.xlsx"

    top_movies = pd.DataFrame(
        {
            "title": ["The Shawshank Redemption", "The Godfather"],
            "release_year": [1994, 1972],
            "imdb_rating": [9.3, 9.2]
        }
    )

    load_top_movies_to_excel(
        top_movies,
        output_file
    )

    assert output_file.exists()

    saved_report = pd.read_excel(output_file)

    assert len(saved_report) == 2
    assert list(saved_report.columns) == [
        "title",
        "release_year",
        "imdb_rating"
    ]
    assert saved_report.loc[0, "imdb_rating"] == 9.3

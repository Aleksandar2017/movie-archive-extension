import pandas as pd

from extractor import extract_movies_data


def test_extract_movies_data_reads_existing_csv(tmp_path):
    """
    Verify that an existing CSV file is loaded as a DataFrame.
    """

    source_file = tmp_path / "movies.csv"
    source_file.write_text(
        "title,release_year\nTitanic,1997\nGladiator,2000\n",
        encoding="utf-8"
    )

    result = extract_movies_data(source_file)

    assert isinstance(result, pd.DataFrame)
    assert len(result) == 2
    assert list(result.columns) == ["title", "release_year"]
    assert result.loc[0, "title"] == "Titanic"


def test_extract_movies_data_returns_none_for_missing_file(
    tmp_path,
    capsys
):
    """
    Verify that a missing CSV file is handled without a crash.
    """

    missing_file = tmp_path / "missing_movies.csv"

    result = extract_movies_data(missing_file)
    captured_output = capsys.readouterr()

    assert result is None
    assert "was not found" in captured_output.out

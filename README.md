# Movie Archive Extension using OMDb Web Service

## Author

**Aleksandar Brankovikj**

Skopje, N. Macedonia

Educational Project for **ITAcademy Belgrade**

---

# Project Overview

This project extends an existing movie archive by retrieving additional movie information from the OMDb Web API.

The application follows the ETL (Extract – Transform – Load) approach:

- Extract movie data from a CSV file
- Transform the data by requesting additional information from the OMDb API
- Load the enriched movie archive into an XML file
- Generate a Top 10 IMDb Movies report in Excel format

---

# Project Structure

```
movie_archive_extension/

│
├── data/
│   └── movies.csv
│
├── output/
│   ├── movies.xml
│   └── top_10_movies.xlsx
│
├── tests/
│   ├── test_extractor.py
│   ├── test_web_service.py
│   ├── test_transformer.py
│   └── test_loader.py
│
├── extractor.py
├── web_service.py
├── transformer.py
├── loader.py
├── main.py
│
├── README.md
└── TEST_REPORT.md
```

---

# Technologies

- Python 3
- Pandas
- Requests
- Pytest
- OMDb Web API

---

# Features

- Read movie data from CSV
- Retrieve movie information from OMDb
- Add IMDb rating
- Add actors
- Add IMDb votes
- Export enriched movie archive to XML
- Generate Top 10 IMDb Movies Excel report
- Automated testing using Pytest

---

# Generated Output

Running the application generates:

```
output/

movies.xml

top_10_movies.xlsx
```

---

# Running the Application

```
python main.py
```
## OMDb API Key

Before running the application, replace:

```python
api_key = "YOUR_API_KEY"
```

with your personal OMDb API key in the `main.py` file.

---

# Running Automated Tests

```
python -m pytest -v
```

---

# Educational Purpose

This project was developed as an educational assignment for the **Data Management and Storage with Python** course at **ITAcademy Belgrade**.

The purpose of the project is to demonstrate:

- ETL pipeline implementation
- Working with Web APIs
- Data transformation using Pandas
- XML and Excel export
- Automated software testing using Pytest
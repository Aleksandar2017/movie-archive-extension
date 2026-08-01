# Test Report

## Project

Movie Archive Extension using OMDb Web Service

---

## Author

Aleksandar Brankovikj

Skopje, N. Macedonia

Educational Project for ITAcademy Belgrade

---

# Test Environment

Language:
Python 3

Libraries:

- Pandas
- Requests
- Pytest

Operating System:

Windows 11

---

# Manual Testing

The following functionality was manually verified:

| Test Case | Status |
|------------|--------|
| CSV file successfully loaded | PASS |
| Movie data successfully enriched | PASS |
| OMDb API communication | PASS |
| API error handling | PASS |
| XML export | PASS |
| Excel export | PASS |
| Top 10 IMDb sorting | PASS |

---

# Automated Testing

Framework:

Pytest

Executed Tests:

- Extractor tests
- Web Service tests
- Transformer tests
- Loader tests

Result:

Total Tests: **10**

Passed: **10**

Failed: **0**

Result:

**PASS**

---

# Conclusion

The application successfully completed all manual and automated tests.

The ETL workflow performs as expected:

- Extract
- Transform
- Load

The generated XML and Excel files contain the expected output.

No critical defects were identified during testing.
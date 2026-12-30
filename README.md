# DORA Metrics Analyzer

A Python-based tool to calculate the four DORA metrics from deployment
history stored in a CSV file.

## DORA Metrics

1. Deployment Frequency
2. Lead Time for Changes
3. Change Failure Rate
4. Time to Restore Service

## Technologies Used

- Python 3.11
- Pytest
- Git and GitHub
- GitHub Actions (CI)

## Project Structure

```text
dora-week/
├── data/
│   └── deploys.csv
├── tests/
│   └── test_dora.py
├── .github/
│   └── workflows/
│       └── ci.yml
├── dora.py
├── requirements.txt
└── README.md




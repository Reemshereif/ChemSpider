# ChemSpider REST API Client

A Python client built to query the Royal Society of Chemistry **ChemSpider REST API** (`v1`) for chemical compounds and drugs, structured with a result class, formatted console summary output, environment-based API key management, and network/API error handling.

## Features

- Searches ChemSpider compounds by name using the `v1` filter workflow (`queryId`, status polling, and result IDs).
- Encapsulates search data and formatted display in `ChemSpiderResult`.
- Loads `CHEMSPIDER_API_KEY` securely from a local `.env` file using `python-dotenv`.
- Handles network and HTTP errors gracefully with `try / except`.

## Project Structure

```text
.
├── .env              # Local environment variables (ignored by Git)
├── .gitignore        # Excludes virtual environments, .env, and cache files
├── chem.py           # Main script with ChemSpiderResult and API logic
├── README.md         # Project documentation
└── requirements.txt  # Python dependencies

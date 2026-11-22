# LinkedIn & Google Jobs Scraper with AI-Powered Job Analysis

A Python-based job discovery and analysis tool that collects job listings from LinkedIn and Google Jobs, stores them locally, evaluates job-description alignment, and enriches listings with company background information.

The goal is to go beyond simply collecting job openings — making it easier to discover, organize, and evaluate opportunities from multiple sources.

## Features

- **Multi-source job scraping** — Collect job listings from LinkedIn and Google Jobs.
- **Duplicate detection** — Prevent duplicate listings from being stored.
- **Persistent storage** — Save collected jobs in a local SQLite database.
- **Job alignment scoring** — Analyze job titles and descriptions to calculate an alignment score.
- **Company enrichment** — Retrieve additional background information about companies.
- **Automated processing pipeline** — Scrape, store, enrich, and score jobs through a single execution flow.
- **Data visualization dependencies** — Includes Dash and Plotly for job data visualization.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core application logic |
| Selenium | Browser automation and web scraping |
| BeautifulSoup | HTML parsing |
| Requests | HTTP requests |
| SQLite | Local job data storage |
| SQLAlchemy | Database interaction |
| Pandas | Data processing |
| Google Generative AI | AI-powered analysis/enrichment |
| Dash | Dashboard interface |
| Plotly | Data visualization |
| WebDriver Manager | Browser driver management |

## How It Works

```mermaid
flowchart TD
    A[Start Application] --> B[Scrape LinkedIn Jobs]
    A --> C[Scrape Google Jobs]
    B --> D[Combine Job Listings]
    C --> D
    D --> E[Save to Database]
    E --> F[Remove / Avoid Duplicates]
    F --> G[Identify Unscored Jobs]
    G --> H[Calculate Job Alignment Score]
    H --> I[Enrich Company Information]
    I --> J[Save Updates]
    J --> K[Dashboard / Visualization]
```

## Project Structure

```text
.
├── analyser/
│   └── alignment_scorer.py
├── db/
│   └── database.py
├── scraper/
│   ├── linkedin_scraper.py
│   ├── googlejobs_scraper.py
│   └── company_enricher.py
├── config.py
├── main.py
├── requirements.txt
└── jobs.db
```

### Components

| Module | Description |
|---|---|
| `main.py` | Orchestrates the scraping, storage, scoring, and enrichment workflow |
| `scraper/linkedin_scraper.py` | Collects job listings from LinkedIn |
| `scraper/googlejobs_scraper.py` | Collects job listings from Google Jobs |
| `scraper/company_enricher.py` | Retrieves company background information |
| `analyser/alignment_scorer.py` | Calculates job alignment scores |
| `db/database.py` | Database models, sessions, and job persistence |
| `config.py` | Configuration settings |
| `jobs.db` | Local SQLite database |

## Installation

### 1. Clone the repository

```bash
git clone https://github.com/sikker357/final-internship_LINKEDIN-JOB-SCRAPER.git
```

### 2. Navigate to the project directory

```bash
cd final-internship_LINKEDIN-JOB-SCRAPER
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows**

```bash
venv\Scripts\activate
```

**Linux / macOS**

```bash
source venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## Usage

Run the main application:

```bash
python main.py
```

The application will:

1. Scrape job listings from LinkedIn.
2. Scrape job listings from Google Jobs.
3. Combine collected listings.
4. Save new jobs while filtering duplicates.
5. Identify jobs that have not yet been scored.
6. Calculate alignment scores.
7. Enrich job listings with company background information.
8. Save the processed data to the database.

## Data Storage

The project uses SQLite for local persistence.

Job listings are stored in `jobs.db`, allowing previously collected jobs to remain available between runs and reducing duplicate records.

The database is managed through SQLAlchemy.

## Job Analysis

Collected jobs are passed to the alignment-scoring module, which evaluates job titles and descriptions and assigns an alignment score.

The project also includes company enrichment functionality to supplement job listings with additional company information.

## Future Improvements

- Add configurable job search keywords and locations.
- Introduce salary and experience filters.
- Improve job matching using customizable skill profiles.
- Add job application tracking.
- Implement job alert notifications.
- Improve duplicate detection across different job sources.
- Add a dedicated dashboard for filtering, searching, and visualizing collected jobs.
- Add structured logging and error handling.
- Support exporting job listings to CSV or Excel.

## Disclaimer

This project is intended for educational and personal research purposes.

Web scraping may be subject to the terms of service, access restrictions, rate limits, and other policies of the websites involved. Users are responsible for ensuring that their usage complies with applicable terms and regulations.

---

**Built with Python to simplify job discovery and opportunity analysis.**

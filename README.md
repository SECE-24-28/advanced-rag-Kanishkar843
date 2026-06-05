# Advanced RAG - Web Scraping Agentic Agent

An agentic web scraping tool that automatically crawls the **Sri Eshwar College of Engineering (SECE)** website, discovers all internal links, cleans and filters them, and scrapes page content for downstream processing (e.g., RAG pipelines).

## Features

- **Automatic Link Discovery** — Crawls the SECE homepage and extracts all internal links.
- **Smart URL Cleaning** — Removes anchor fragments, filters non-main-domain URLs, and skips file downloads (PDF, images, docs, etc.).
- **Full-Site Content Scraping** — Scrapes title and text content from every discovered page.
- **Progress Tracking** — Uses `tqdm` for a real-time progress bar during scraping.
- **JSON Export** — Saves all scraped data to a structured `scraped_data.json` file.

## Requirements

- Python 3.8+
- Dependencies listed in `requirements.txt`

## Installation

```bash
pip install -r requirements.txt
```

## Usage

Run the scraper:

```bash
python webscraping_agentic_agent.py
```

The script will:

1. **Verify connection** to the target website
2. **Parse the homepage** and display the page title
3. **Extract all internal links** from the homepage
4. **Clean and filter** the discovered URLs
5. **Test scraping** on a single page
6. **Scrape all pages** with a progress bar
7. **Save results** to `scraped_data.json`

## Output

The scraper produces a `scraped_data.json` file with the following structure:

```json
[
  {
    "url": "https://sece.ac.in/department-aiml/",
    "title": "Department - AI & ML - Sri Eshwar Engineering College",
    "content": "Full text content of the page..."
  }
]
```

## Project Structure

```
├── webscraping_agentic_agent.py   # Main scraper script
├── requirements.txt               # Python dependencies
├── README.md                      # Project documentation
└── scraped_data.json              # Output (generated after running)
```

## Pipeline Overview

```
Homepage (sece.ac.in)
        │
        ▼
  Extract Links (157 raw links)
        │
        ▼
  Clean & Filter (104 clean URLs)
        │
        ▼
  Scrape Each Page (title + content)
        │
        ▼
  Export to JSON (scraped_data.json)
```

## License

This project is for educational purposes.

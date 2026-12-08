# Web Scraping & Data Analysis with Python

A collection of small projects where I practice web scraping and data
manipulation. Everything here was built on a phone (Android), using
Termux and CodeSnack IDE — just a phone and a lot of curiosity.

## Projects

### 🇧🇷 IBGE Districts ETL

File: `ETL-ibge.py`

A complete ETL pipeline using real data from the official Brazilian
statistics API (IBGE). It loads district data, recursively cleans
malformed JSON (whitespace in keys at any nesting depth), flattens
5-level nested dictionaries into clean columns, and exports an
Excel-ready CSV.

What I learned here:

- Writing a recursive function with type dispatch (`isinstance`)
- Safe navigation of nested dicts with chained `.get()` + fallbacks
- Flattening nested JSON into DataFrame columns with `.apply()` + `lambda`
- Debugging silent failures: a column full of `N/A` means a wrong key
  in the path, not missing data
- Building reusable pipelines: the same code works for any municipality

### Municipality Fetcher (work in progress)

File: `project2(preview).py`

Fetches districts for any Brazilian municipality by its IBGE code and
caches the JSON locally, so the pipeline can run offline without
hitting the API again. Proves the cleaning pipeline is reusable:
same structure, different city, zero code changes.

### JSON Quote Scraper

File: `Pandas_preview.py`

A scraper that talks directly to a public JSON API
(quotes.toscrape.com) instead of parsing HTML. It fetches the raw data,
deserializes it into Python dictionaries and loads everything into a
pandas DataFrame, flattening nested fields like author names with
`.apply()` and `lambda`.

What I learned here:

- Consuming REST endpoints with `requests`
- Deserializing JSON into native Python structures
- Normalizing nested data into clean DataFrame columns

### Exploratory Analysis with Pandas

File: `Basic_scraper.py`

Takes the raw data collected by the scraper and turns it into something
actually analyzable: cleaning columns, creating derived fields and
running simple aggregations to explore the dataset.

What I learned here:

- Building DataFrames from lists of dictionaries
- Column transformation with `.apply()`
- Basic data cleaning and aggregation

## Environment

Developed 100% on Android (Termux + CodeSnack IDE, Python 3.12+),
which proves you don't need a fancy machine to start learning
data engineering.

## How to run

```
pip install requests pandas
python ETL-ibge.py
```

## Roadmap

- [x] Export results to CSV
- [x] Reuse the pipeline with a different city (Rio de Janeiro)
- [ ] Finish the multi-city fetcher
- [ ] Add pagination to the quote scraper
- [ ] Unit tests for the recursive cleaner

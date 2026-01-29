# Python Web Scraper

A robust web crawler built in Python that can recursively crawl websites to extract links and images. It features both a simple synchronous implementation and a high-performance asynchronous implementation using `aiohttp` and `asyncio`.

## Features

*   **URL Normalization**: Standardizes URLs to avoid duplicate crawling.
*   **Recursive Crawling**: Automatically follows links to crawl entire domains.
*   **Data Extraction**: Extracts H1 titles, paragraphs, outgoing links, and image URLs.
*   **Domain Restriction**: Ensures the crawler stays within the specified domain (no crawling the entire internet!).
*   **Concurrency**: Includes an optimizing async version to crawl multiple pages simultaneously.
*   **Politeness**: Sets a custom User-Agent to identify the bot.

## Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/bytebender77/Web_scrape.git
    cd Web_scrape
    ```

2.  **Install dependencies:**
    This project uses `uv` for dependency management, or you can install directly with pip.
    ```bash
    # Using uv (recommended)
    uv sync
    
    # Or using pip
    pip install requests beautifulsoup4 aiohttp
    ```

## Usage

### Synchronous Crawler (Simple)
The synchronous version visits one page at a time. Good for learning and debugging.

```bash
uv run main.py https://wagslane.dev
```

### Asynchronous Crawler (Fast) 🚀
The async version visits multiple pages concurrently, making it significantly faster for larger sites.

```bash
uv run main_async.py https://wagslane.dev
```

## Running Tests

The project includes a comprehensive suite of unit tests for URL normalization, HTML parsing, and data extraction.

```bash
uv run -m unittest
```

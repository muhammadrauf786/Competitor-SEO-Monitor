# Competitor SEO Monitor

A Marketing Automation script that scans a competitor's sitemap, extracts article structures (H1/H2), and uses an LLM to deduce their target keywords. The output is a structured CSV "Content Gap" report.

## Features
- **Ethical Scraping:** Automatically reads and respects the competitor's `robots.txt` before fetching any URLs.
- **HTML Structure Logging:** Parses header tags and word counts to reverse-engineer content structure.
- **AI Keyword Deduction:** Instead of relying on META keywords (which are obsolete), the LLM reads the text and deduces the true target SEO keywords.

## Setup & Installation
1. Ensure Python 3.9+ is installed.
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Set your environment variables in `.env`:
   ```text
   OPENAI_API_KEY=sk-...
   ```

## Usage
Run the pipeline via CLI:
```bash
python -m src.gap_report --url "https://example-competitor.com" --limit 5
```

> **White-Hat Educational Disclaimer:** This tool is for educational purposes. It strictly adheres to `robots.txt` directives. Ensure you only monitor public data and do not overload the target server with requests.

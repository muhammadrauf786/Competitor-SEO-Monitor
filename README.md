# Competitor SEO Monitor: Sitemap to Content Gap Sketch

A Python sketch of rival blog monitoring: read a competitor sitemap, extract article headings, ask a language model for likely target keywords, and write a CSV report. The shell is real. The article content is not.

Write-up with honest limits: https://muhammadrauf.com/competitor-seo-monitor-sitemap-content-gap/

## Honest scope first

This is an educational pipeline sketch, not a content planning input. Read this before using it for Monday planning.

- The article scraper never fetches the address it is given. Every row describes one hardcoded AI startup page: same headline, same two subheadings, same twenty five words, whatever the competitor or niche. No fixture label reaches the CSV.
- Discovery takes the first addresses in sitemap order, five by default. Last modified dates are discarded, there is no memory between runs, and nested sitemap indexes are treated as articles. New articles are not detected.
- If the sitemap request fails or returns a non success status, two invented blog addresses are reported as if discovered, and the run exits as success.
- Robots handling is partial: a failed robots read assumes allowed, the permission check uses a wildcard agent while requests carry a generic library agent, crawl delay is ignored, requests fire back to back, and skipped addresses are not recorded.
- Without a model key, keywords are a fixed answer: AI Startups, Machine Learning, Python. With a key, the model deduces keywords from the hardcoded fixture text. Client construction happens before the key check, so a clean machine can raise first.
- Model output is unvalidated. A missing primary keyword becomes an empty cell, secondary keywords returned as one string join character by character, and a null value can crash the writer. Competitor text rides into the prompt with no separation from analyst instructions.
- The gap report has one side. Your own site is never fetched or compared, and there is no ranking, volume, difficulty, date, or demand evidence in the columns.
- The CSV filename is fixed and overwritten every run, with no competitor, date, or run metadata. Headline text is written unchecked, including spreadsheet formula risk.
- The old README contained a key shaped value in its setup example, removed here. If it was ever real, revoke and rotate it, because history keeps it.
- Requirements are unpinned, and the test runner and XML parser library are missing from them. The limit flag is unvalidated. The model name is hardcoded with no timeout, retry, or cost cap.

## What is in the code

- Sitemap parser: robots filtered address discovery, or invented fallback addresses on failure.
- SEO analyser: hardcoded article fixture plus model or fixed keyword deduction.
- Gap report: command line entry point, printed summary, CSV export.

## Installation

```bash
git clone https://github.com/muhammadrauf786/Competitor-SEO-Monitor.git
cd Competitor-SEO-Monitor
pip install -r requirements.txt
python -m src.gap_report --url "https://example-competitor.com" --limit 5
```

## Configuration

Environment variable names referenced by the code:

- `OPENAI_API_KEY`

Use placeholders only in documentation, never a real secret or key. Article text leaves your machine in the model request when a key is set.

## Testing

Two tests cover a robots parser that was never loaded and the no key keyword path. No test covers sitemap indexes, robots failure, invented fallback addresses, or malformed model replies, and the test runner is missing from requirements.

No competitor site, dependency, or model was run in the 27 December 2026 check. This README is based on a static trace of the committed source.

## Build order

1. Real article fetching with loud failures. No hardcoded page, no invented sitemap addresses, errors recorded in the report.
2. Proper discovery: sitemap locations from the robots file, index following, compressed sitemaps, last modified dates kept, recency order.
3. Monitor memory: seen addresses, dates, and content hashes stored, each run diffed against the last, new and changed articles reported first.
4. Polite identified requests: honest user agent, crawl delay honoured, pauses between requests, stop or flag when robots rules cannot be read.
5. Real targeting signals and validated model output, with any fixed sample answer labelled inside the report.
6. Your own site on the other side of the gap, dated history that never overwrites, formula escaping, meaningful exit codes, pinned requirements.

## Disclaimer

Monitor public pages only, respect robots rules and server load, identify your requests honestly, and check the target site terms before automated access. Never present fixture or deduced data as measured competitor evidence.

## Contributing

See [CONTRIBUTING.md](CONTRIBUTING.md). Fixture content must never be presented as a competitor article, and no gap ships without your own site compared.

## License

MIT, see [LICENSE](LICENSE).

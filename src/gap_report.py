import pandas as pd
import argparse
from src.sitemap_parser import SitemapParser
from src.seo_analyzer import SEOAnalyzer

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--url", type=str, default="https://example-competitor.com")
    parser.add_argument("--limit", type=int, default=5, help="Limit number of articles to process")
    args = parser.parse_args()

    print(f"Generating SEO Gap Report for {args.url}")
    
    parser_bot = SitemapParser(args.url)
    urls = parser_bot.get_urls()[:args.limit]
    
    analyzer = SEOAnalyzer()
    
    report_data = []
    
    for url in urls:
        article_data = analyzer.scrape_article(url)
        if not article_data:
            continue
            
        print(f"Analyzing AI Keywords for {url}...")
        kw_data = analyzer.analyze_keywords(article_data['content'])
        
        report_data.append({
            "URL": url,
            "Primary Keyword": kw_data.get('primary_keyword'),
            "Secondary Keywords": ", ".join(kw_data.get('secondary_keywords', [])),
            "Word Count": article_data['word_count'],
            "H1 Tags": " | ".join(article_data['h1']),
            "H2 Tags": " | ".join(article_data['h2']),
        })
        
    if report_data:
        df = pd.DataFrame(report_data)
        output_file = "competitor_seo_gap_report.csv"
        df.to_csv(output_file, index=False)
        print("\n--- Content Gap Report Summary ---")
        print(df[['Primary Keyword', 'Word Count', 'H1 Tags']].head())
        print(f"\nSaved full report to {output_file}")
    else:
        print("No data collected.")

if __name__ == "__main__":
    main()

import pytest
from src.sitemap_parser import SitemapParser
from src.seo_analyzer import SEOAnalyzer

def test_robots_txt_allow():
    parser = SitemapParser("https://example.com")
    assert parser.can_fetch("https://example.com/blog")

def test_analyzer_no_key():
    analyzer = SEOAnalyzer()
    analyzer.client.api_key = None
    res = analyzer.analyze_keywords("This is a blog about AI.")
    assert "primary_keyword" in res

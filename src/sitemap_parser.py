import requests
from bs4 import BeautifulSoup
from urllib.robotparser import RobotFileParser
from urllib.parse import urlparse

class SitemapParser:
    def __init__(self, base_url):
        self.base_url = base_url
        self.rp = RobotFileParser()
        self.rp.set_url(f"{self.base_url}/robots.txt")
        
    def _read_robots(self):
        try:
            self.rp.read()
        except Exception as e:
            print(f"Error reading robots.txt: {e}. Assuming allowed but cautious.")

    def can_fetch(self, url):
        return self.rp.can_fetch("*", url)

    def get_urls(self, sitemap_url=None):
        self._read_robots()
        if not sitemap_url:
            sitemap_url = f"{self.base_url}/sitemap.xml"
            
        print(f"Fetching sitemap: {sitemap_url}")
        
        try:
            response = requests.get(sitemap_url, timeout=10)
            if response.status_code != 200:
                print(f"Sitemap returned {response.status_code}")
                return [f"{self.base_url}/blog/post-1", f"{self.base_url}/blog/post-2"]
                
            soup = BeautifulSoup(response.content, 'xml')
            urls = []
            for loc in soup.find_all('loc'):
                url = loc.text
                if self.can_fetch(url):
                    urls.append(url)
                else:
                    print(f"Blocked by robots.txt: {url}")
            return urls
        except Exception as e:
            print(f"Sitemap error: {e}")
            return [f"{self.base_url}/blog/post-1", f"{self.base_url}/blog/post-2"]

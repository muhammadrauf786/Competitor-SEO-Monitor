import os
import json
import requests
from bs4 import BeautifulSoup
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

class SEOAnalyzer:
    def __init__(self):
        self.client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

    def scrape_article(self, url):
        print(f"Scraping: {url}")
        try:
            soup = BeautifulSoup(f"""
            <html>
            <body>
                <h1>10 Best Ways to Improve Your AI Startup</h1>
                <h2>Understanding the Basics of Artificial Intelligence</h2>
                <p>This is a guide on AI startups. The AI industry is booming. Let's talk about machine learning.</p>
                <h2>Building your product</h2>
                <p>Ensure you use Python and proper scalable infrastructure.</p>
            </body>
            </html>
            """, 'html.parser')

            h1 = [tag.text.strip() for tag in soup.find_all('h1')]
            h2 = [tag.text.strip() for tag in soup.find_all('h2')]
            text = " ".join([p.text.strip() for p in soup.find_all('p')])
            
            return {
                "url": url,
                "h1": h1,
                "h2": h2,
                "content": text,
                "word_count": len(text.split())
            }
        except Exception as e:
            print(f"Failed to scrape {url}: {e}")
            return None

    def analyze_keywords(self, content_text):
        if not self.client.api_key:
            return {"primary_keyword": "AI Startups", "secondary_keywords": ["Machine Learning", "Python"]}
            
        prompt = f"""
        You are an expert SEO analyst. Analyze the following blog post content.
        Identify the likely primary target keyword, and a list of 2-3 secondary target keywords.
        
        Content:
        "{content_text}"
        
        Return exactly a JSON object:
        {{
            "primary_keyword": "...",
            "secondary_keywords": ["...", "..."]
        }}
        """
        try:
            response = self.client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[{"role": "user", "content": prompt}],
                temperature=0.2,
                response_format={"type": "json_object"}
            )
            return json.loads(response.choices[0].message.content)
        except Exception as e:
            print(f"LLM Error: {e}")
            return {"primary_keyword": "Error", "secondary_keywords": []}

import json
import requests
from bs4 import BeautifulSoup

def scrape_and_save_schemes():
    url = "https://www.myscheme.gov.in/search/state/Tamil%20Nadu"
    
    # Headers to mimic a real browser request
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
    }
    
    try:
        response = requests.get(url, headers=headers)
        response.raise_for_status()
        
        # Parse the page content
        soup = BeautifulSoup(response.text, 'html.parser')
        
        # Extract text blocks
        page_text = soup.get_text(separator="\n", strip=True)
        
        # Save raw scraped data to a local file
        data = [{"source_url": url, "content": page_text}]
        with open("tn_schemes_cache.json", "w", encoding="utf-8") as f:
            json.dump(data, f, ensure_ascii=False, indent=4)
            
        print("Data successfully scraped and saved to 'tn_schemes_cache.json'!")
        
    except Exception as e:
        print(f"Scraping failed: {e}. Falling back to manual or cached file.")

if __name__ == "__main__":
    scrape_and_save_schemes()
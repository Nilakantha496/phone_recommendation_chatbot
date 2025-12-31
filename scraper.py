import requests
from bs4 import BeautifulSoup
import pandas as pd
import time
import json
import re

class PhoneScraper:
    def __init__(self):
        self.session = requests.Session()
        self.session.headers.update({
            'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36'
        })
    
    def scrape_gsmarena(self, brand, model):
        """Scrape phone specifications from GSMArena"""
        try:
            # This is a simplified version - in production, you'd need proper URL construction
            url = f"https://www.gsmarena.com/{brand}_{model}-"
            response = self.session.get(url)
            soup = BeautifulSoup(response.content, 'html.parser')
            
            # Extract basic info (simplified)
            phone_data = {
                'name': f"{brand} {model}",
                'brand': brand,
                'price': self.extract_price(soup),
                'specs': self.extract_specs(soup)
            }
            
            return phone_data
            
        except Exception as e:
            print(f"Error scraping {brand} {model}: {e}")
            return None
    
    def extract_price(self, soup):
        """Extract price information"""
        # GSMArena doesn't always have prices, so we'll use a fallback
        price_elements = soup.find_all(text=re.compile(r'\$|\£|\€'))
        for element in price_elements:
            price_match = re.search(r'[\$£€](\d+)', element)
            if price_match:
                return int(price_match.group(1))
        return None
    
    def extract_specs(self, soup):
        """Extract technical specifications"""
        specs = {}
        
        # Find specification tables
        tables = soup.find_all('table')
        for table in tables:
            rows = table.find_all('tr')
            for row in rows:
                cells = row.find_all(['td', 'th'])
                if len(cells) >= 2:
                    key = cells[0].get_text(strip=True)
                    value = cells[1].get_text(strip=True)
                    if key and value:
                        specs[key] = value
        
        return specs
    
    def calculate_scores_from_specs(self, specs):
        """Calculate performance scores based on technical specifications"""
        # This is a simplified scoring algorithm
        camera_score = 0
        battery_score = 0
        performance_score = 0
        
        # Camera scoring (simplified)
        if 'Main Camera' in specs:
            camera_info = specs['Main Camera']
            if 'MP' in camera_info:
                mp_match = re.search(r'(\d+)MP', camera_info)
                if mp_match:
                    megapixels = int(mp_match.group(1))
                    camera_score = min(10, megapixels / 12)  # Normalize to 10
        
        # Battery scoring
        if 'Battery' in specs:
            battery_info = specs['Battery']
            mah_match = re.search(r'(\d+) mAh', battery_info)
            if mah_match:
                mah = int(mah_match.group(1))
                battery_score = min(10, mah / 500)  # Normalize to 10
        
        # Performance scoring (simplified)
        if 'Chipset' in specs:
            chipset = specs['Chipset']
            if 'Snapdragon 8' in chipset:
                performance_score = 9
            elif 'Snapdragon 7' in chipset:
                performance_score = 7
            elif 'Dimensity' in chipset:
                performance_score = 8
            else:
                performance_score = 6
        
        return {
            'camera_score': round(camera_score, 1),
            'battery_score': round(battery_score, 1),
            'performance_score': round(performance_score, 1)
        }

def update_phone_data():
    """Update phone database with latest information"""
    scraper = PhoneScraper()
    
    # List of phones to scrape (simplified)
    phones_to_scrape = [
        {'brand': 'samsung', 'model': 'galaxy-s24-ultra'},
        {'brand': 'apple', 'model': 'iphone-15-pro'},
        {'brand': 'google', 'model': 'pixel-8-pro'}
    ]
    
    updated_data = []
    
    for phone in phones_to_scrape:
        print(f"Scraping {phone['brand']} {phone['model']}...")
        data = scraper.scrape_gsmarena(phone['brand'], phone['model'])
        
        if data and data['specs']:
            scores = scraper.calculate_scores_from_specs(data['specs'])
            data.update(scores)
            updated_data.append(data)
        
        time.sleep(2)  # Be respectful to the server
    
    # Save updated data
    if updated_data:
        df = pd.DataFrame(updated_data)
        df.to_csv('data/updated_phones.csv', index=False)
    
    return len(updated_data)
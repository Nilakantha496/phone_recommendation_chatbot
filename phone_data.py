import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
import json

plt.switch_backend('Agg')

class PhoneDatabase:
    def __init__(self):
        self.df = self.load_phone_data()

    def load_phone_data(self):
        try:
            # Enhanced 2025 phones for Indian market with comprehensive specs
            phone_data = {
                'name': [
                    # Premium Flagships 2025 (12 phones)
                    'iPhone 17 Pro Max', 'Samsung Galaxy S25 Ultra', 'OnePlus 13 Pro', 
                    'Google Pixel 10 Pro', 'Xiaomi 15 Ultra', 'Vivo X200 Pro',
                    'Oppo Find X8 Pro', 'Asus ROG Phone 9', 'Sony Xperia 1 VI',
                    'Nothing Phone 3 Pro', 'Motorola Edge 50 Ultra', 'Realme GT 5 Pro',
                    
                    # Mid-Range 2025 (16 phones)
                    'OnePlus 13R', 'Samsung Galaxy A56 5G', 'Vivo V31 Pro+',
                    'Xiaomi 14T Pro', 'Realme GT 5', 'Motorola Edge 50 Pro',
                    'Nothing Phone 3', 'iQOO 13', 'Poco F7 Pro', 'Oppo Reno 12 Pro',
                    'Google Pixel 9a', 'Samsung Galaxy S24 FE', 'Xiaomi 14 Lite',
                    'Realme 12 Pro+', 'Vivo T2 Pro', 'Infinix Zero 30 Ultra',
                    
                    # Budget Segment 2025 (15 phones)
                    'Samsung Galaxy M57', 'Redmi Note 14 Pro+', 'Realme Narzo 80 Pro',
                    'Poco X7 Pro', 'Vivo T3 Pro', 'Motorola G85 5G',
                    'Tecno Camon 30 Pro', 'Infinix Note 40 Pro', 'Realme 12 Lite',
                    'Samsung Galaxy A25', 'Xiaomi Redmi 13', 'Oppo A98',
                    'Vivo Y100', 'Motorola E50', 'Nokia G50'
                ],
                'brand': [
                    # Premium
                    'Apple', 'Samsung', 'OnePlus', 'Google', 'Xiaomi', 'Vivo',
                    'Oppo', 'Asus', 'Sony', 'Nothing', 'Motorola', 'Realme',
                    # Mid-Range
                    'OnePlus', 'Samsung', 'Vivo', 'Xiaomi', 'Realme', 'Motorola',
                    'Nothing', 'iQOO', 'Poco', 'Oppo', 'Google', 'Samsung',
                    'Xiaomi', 'Realme', 'Vivo', 'Infinix',
                    # Budget
                    'Samsung', 'Xiaomi', 'Realme', 'Poco', 'Vivo', 'Motorola',
                    'Tecno', 'Infinix', 'Realme', 'Samsung', 'Xiaomi', 'Oppo',
                    'Vivo', 'Motorola', 'Nokia'
                ],
                'price': [
                    # Premium (INR) - 12 phones
                    154900, 139999, 79999, 94999, 89999, 99999,
                    92999, 89999, 124999, 69999, 74999, 65999,
                    # Mid-Range (INR) - 16 phones
                    44999, 41999, 46999, 52999, 39999, 35999, 
                    49999, 45999, 37999, 42999, 43999, 46999,
                    34999, 38999, 32999, 35999,
                    # Budget (INR) - 15 phones
                    29999, 34999, 22999, 27999, 26999, 21999,
                    24999, 23999, 18999, 25999, 19999, 22999,
                    20999, 17999, 21999
                ],
                'camera_score': [
                    # Premium
                    10, 10, 9, 10, 9, 10, 9, 8, 10, 8, 9, 9,
                    # Mid-Range
                    8, 8, 9, 8, 8, 8, 8, 8, 8, 9, 9, 8, 7, 8, 7, 8,
                    # Budget
                    7, 8, 7, 7, 7, 7, 8, 7, 6, 7, 6, 7, 6, 6, 6
                ],
                'battery_score': [
                    # Premium
                    9, 9, 10, 9, 9, 9, 8, 10, 8, 8, 9, 9,
                    # Mid-Range
                    9, 8, 8, 9, 9, 8, 8, 9, 9, 8, 8, 8, 9, 8, 9, 9,
                    # Budget
                    9, 8, 8, 8, 8, 8, 8, 9, 7, 8, 8, 7, 8, 7, 7
                ],
                'performance_score': [
                    # Premium
                    10, 10, 10, 10, 10, 10, 9, 10, 9, 9, 9, 9,
                    # Mid-Range
                    8, 8, 8, 9, 9, 8, 8, 9, 9, 8, 8, 9, 8, 8, 8, 8,
                    # Budget
                    7, 8, 8, 8, 7, 7, 7, 7, 7, 7, 6, 6, 6, 6, 6
                ],
                'display_size': [
                    # Premium
                    6.9, 6.9, 6.8, 6.8, 6.8, 6.8, 6.7, 6.9, 6.5, 6.7, 6.7, 6.7,
                    # Mid-Range
                    6.7, 6.6, 6.7, 6.7, 6.7, 6.6, 6.7, 6.8, 6.6, 6.7, 6.1, 6.4, 6.5, 6.7, 6.6, 6.7,
                    # Budget
                    6.7, 6.7, 6.7, 6.7, 6.7, 6.5, 6.7, 6.8, 6.4, 6.5, 6.5, 6.4, 6.5, 6.5, 6.6
                ],
                'storage': [
                    # Premium
                    512, 512, 512, 512, 512, 512, 512, 512, 512, 256, 256, 256,
                    # Mid-Range
                    256, 256, 256, 256, 256, 256, 256, 256, 256, 256, 128, 256, 256, 256, 128, 256,
                    # Budget
                    256, 256, 128, 256, 128, 128, 256, 256, 128, 128, 128, 128, 128, 128, 128
                ],
                'ram': [
                    # Premium
                    12, 16, 16, 16, 16, 16, 12, 16, 12, 12, 12, 12,
                    # Mid-Range
                    16, 12, 12, 12, 12, 12, 12, 12, 12, 12, 8, 8, 8, 12, 8, 12,
                    # Budget
                    8, 12, 8, 12, 8, 8, 12, 12, 6, 8, 6, 8, 8, 6, 6
                ],
                'battery_capacity': [
                    # Premium
                    5000, 5500, 6000, 5000, 5200, 5400, 4800, 6500, 4500, 4700, 5000, 5200,
                    # Mid-Range
                    5500, 5000, 4800, 5100, 5000, 4500, 4700, 5000, 5000, 4600, 4400, 4500, 5000, 4800, 5000, 5200,
                    # Budget
                    6000, 5000, 4500, 5000, 4800, 5000, 5000, 5200, 4500, 5000, 5000, 4500, 5000, 4500, 4800
                ],
                'processor': [
                    # Premium
                    'A19 Pro', 'Snapdragon 8 Gen 4', 'Snapdragon 8 Gen 4', 'Tensor G5', 'Snapdragon 8 Gen 4', 'Dimensity 9400',
                    'Dimensity 9300', 'Snapdragon 8 Gen 4', 'Snapdragon 8 Gen 4', 'Snapdragon 8s Gen 3', 'Dimensity 9200', 'Dimensity 9200',
                    # Mid-Range
                    'Snapdragon 8s Gen 3', 'Exynos 1480', 'Dimensity 8300', 'Dimensity 8300', 'Snapdragon 7+ Gen 3', 'Dimensity 7200',
                    'Snapdragon 8s Gen 3', 'Snapdragon 8s Gen 3', 'Dimensity 8300', 'Dimensity 8200', 'Tensor G4', 'Exynos 1480',
                    'Snapdragon 7 Gen 3', 'Dimensity 7050', 'Dimensity 7200', 'Dimensity 8200',
                    # Budget
                    'Exynos 1380', 'Dimensity 7200 Ultra', 'Dimensity 7050', 'Dimensity 7200', 'Dimensity 7050', 'Snapdragon 6 Gen 2',
                    'Dimensity 8020', 'Dimensity 1300', 'Snapdragon 695', 'Exynos 1280', 'Helio G99', 'Snapdragon 695',
                    'Snapdragon 695', 'Helio G85', 'Snapdragon 480'
                ],
                'refresh_rate': [
                    # Premium
                    120, 120, 120, 120, 120, 120, 120, 165, 120, 120, 144, 144,
                    # Mid-Range
                    120, 120, 120, 120, 120, 144, 120, 144, 120, 120, 90, 120, 90, 120, 120, 120,
                    # Budget
                    120, 120, 90, 120, 120, 120, 120, 120, 90, 120, 90, 90, 120, 90, 90
                ],
                'charging_speed': [
                    # Premium
                    27, 45, 100, 30, 120, 80, 80, 65, 30, 45, 68, 100,
                    # Mid-Range
                    100, 25, 80, 120, 100, 68, 45, 120, 67, 80, 18, 25, 33, 67, 44, 45,
                    # Budget
                    25, 120, 33, 67, 44, 30, 45, 45, 18, 25, 18, 33, 44, 20, 18
                ],
                'best_buy_platform': [
                    # Premium
                    'Apple Store/Flipkart', 'Samsung Store/Amazon', 'Amazon/OnePlus Store', 'Flipkart', 'Amazon/Mi Store', 'Flipkart/Vivo Store',
                    'Flipkart/Oppo Store', 'Amazon/Asus Store', 'Sony Center/Amazon', 'Flipkart', 'Flipkart/Motorola Store', 'Flipkart/Realme Store',
                    # Mid-Range
                    'Amazon/OnePlus Store', 'Samsung Store/Flipkart', 'Flipkart/Vivo Store', 'Amazon/Mi Store', 'Flipkart/Realme Store', 'Flipkart/Motorola Store',
                    'Flipkart', 'Amazon', 'Flipkart', 'Amazon/Oppo Store', 'Flipkart', 'Samsung Store/Amazon',
                    'Amazon/Mi Store', 'Flipkart/Realme Store', 'Amazon/Vivo Store', 'Flipkart',
                    # Budget
                    'Samsung Store/Flipkart', 'Flipkart/Mi Store', 'Amazon/Realme Store', 'Flipkart', 'Amazon/Vivo Store', 'Flipkart/Motorola Store',
                    'Amazon/Tecno Store', 'Flipkart', 'Flipkart/Realme Store', 'Samsung Store/Amazon', 'Amazon/Mi Store', 'Amazon/Oppo Store',
                    'Amazon/Vivo Store', 'Flipkart/Motorola Store', 'Amazon'
                ],
                'india_launch_date': [
                    # Premium
                    'Sep 2025', 'Feb 2025', 'Jan 2025', 'Oct 2025', 'Mar 2025', 'Apr 2025',
                    'May 2025', 'Jun 2025', 'Jul 2025', 'Aug 2025', 'Apr 2025', 'May 2025',
                    # Mid-Range
                    'Feb 2025', 'Mar 2025', 'Apr 2025', 'May 2025', 'Mar 2025', 'Apr 2025',
                    'Jun 2025', 'May 2025', 'Apr 2025', 'May 2025', 'Jul 2025', 'Aug 2025',
                    'Jun 2025', 'Jul 2025', 'May 2025', 'Jun 2025',
                    # Budget
                    'Feb 2025', 'Mar 2025', 'Apr 2025', 'May 2025', 'Apr 2025', 'Mar 2025',
                    'May 2025', 'Jun 2025', 'Apr 2025', 'Feb 2025', 'Mar 2025', 'Apr 2025',
                    'May 2025', 'Jun 2025', 'Jul 2025'
                ],
                'popularity_index': [
                    # Premium
                    95, 92, 88, 85, 82, 80, 78, 75, 70, 72, 68, 65,
                    # Mid-Range
                    78, 85, 82, 80, 75, 72, 70, 68, 74, 71, 76, 73, 69, 67, 65, 62,
                    # Budget
                    90, 88, 85, 82, 80, 78, 75, 72, 70, 68, 65, 63, 60, 58, 55
                ]
            }
            
            df = pd.DataFrame(phone_data)
            
            # Calculate composite scores
            df['overall_score'] = (
                df['camera_score'] * 0.3 + 
                df['battery_score'] * 0.3 + 
                df['performance_score'] * 0.4
            )
            
            # Enhanced use case tags optimized for Indian users with more specific categories
            df['use_cases'] = [
                # Premium 2025 (12 phones)
                ['photography', 'videography', 'status', 'business', 'premium', 'ai_features', 'ios_ecosystem'],
                ['gaming', 'photography', 'productivity', 'status', 'premium', 'spen', 'ai', 'multitasking'],
                ['gaming', 'performance', 'value', 'oxygenos', 'fast_charging', 'ai_gaming', 'smooth_ui'],
                ['photography', 'clean_android', 'ai_features', 'stock_android', 'google_ai', 'camera_quality'],
                ['photography', 'gaming', 'customization', 'value', 'ai_camera', 'miui_features'],
                ['photography', 'selfie', 'design', 'premium', 'ai_enhancement', 'portrait_expert'],
                ['photography', 'design', 'fast_charging', 'coloros', 'premium_feel', 'video_recording'],
                ['gaming', 'performance', 'gaming_features', 'cooling', 'high_refresh_rate', 'gaming_accessories'],
                ['photography', 'display_quality', 'audio_quality', 'pro_features', 'sony_ecosystem'],
                ['design', 'premium_feel', 'gaming', 'glyph_interface', 'ai', 'unique_design'],
                ['clean_android', 'display', 'fast_charging', 'ready_for', 'stock_android', 'business'],
                ['gaming', 'performance', 'fast_charging', 'value', 'youth', 'gaming_features'],
                
                # Mid-Range 2025 (16 phones)
                ['gaming', 'performance', 'value', 'oxygenos', 'fast_charging', 'ai_features', 'premium_midrange'],
                ['reliable', 'battery', 'brand_trust', 'daily_use', 'samsung_ai', 'oneui'],
                ['photography', 'selfie', 'design', 'portrait', 'ai_camera', 'style'],
                ['gaming', 'value', 'customization', 'miui', 'ai_gaming', 'fast_charging'],
                ['gaming', 'performance', 'fast_charging', 'value', 'youth', 'gaming_ready'],
                ['clean_android', 'design', 'reliable', 'stock_android', 'ready_for', 'daily_driver'],
                ['design', 'premium_feel', 'gaming', 'glyph_interface', 'ai', 'transparent_design'],
                ['gaming', 'performance', 'value', 'fast_charging', 'esports', 'gaming_focused'],
                ['gaming', 'value', 'performance', 'poco_ui', 'gaming_features', 'budget_gaming'],
                ['photography', 'design', 'selfie', 'coloros', 'style', 'social_media'],
                ['photography', 'clean_android', 'ai_features', 'stock_android', 'google_ai', 'compact'],
                ['reliable', 'performance', 'brand_trust', 'samsung_ui', 'flagship_feel', 'value'],
                ['value', 'battery', 'customization', 'miui', 'daily_use', 'reliable'],
                ['photography', 'design', 'premium_look', 'value', 'portrait_king', 'style'],
                ['selfie', 'design', 'value', 'style', 'ai_beauty', 'social_media'],
                ['gaming', 'battery', 'value', 'fast_charging', 'big_display', 'entertainment'],
                
                # Budget 2025 (15 phones)
                ['battery', 'reliable', 'brand_trust', 'samsung_ui', 'daily_use', 'long_battery'],
                ['value', 'camera', 'miui', 'fast_charging', 'ai_camera', 'all_rounder'],
                ['gaming', 'value', 'youth', 'performance', 'esports_ready', 'budget_gaming'],
                ['gaming', 'performance', 'value', 'poco_ui', 'gaming_features', 'smooth_gaming'],
                ['selfie', 'design', 'value', 'style', 'ai_beauty', 'social_media'],
                ['clean_android', 'reliable', 'battery', 'stock_android', 'daily_driver', 'basic_needs'],
                ['photography', 'value', 'camera_focused', 'ai_camera', 'content_creation', 'budget_camera'],
                ['battery', 'big_display', 'fast_charging', 'value', 'entertainment', 'media_consumption'],
                ['basic', 'value', 'reliable', 'daily_use', 'entry_level', 'budget_friendly'],
                ['reliable', 'brand_trust', 'samsung_ui', 'daily_use', 'balanced', 'mid_budget'],
                ['basic', 'value', 'miui', 'reliable', 'entry_level', 'daily_use'],
                ['design', 'selfie', 'coloros', 'style', 'basic_photography', 'social_media'],
                ['battery', 'design', 'value', 'basic_needs', 'reliable', 'daily_use'],
                ['basic', 'clean_android', 'reliable', 'stock_android', 'entry_level', 'essential'],
                ['reliable', 'brand_trust', 'stock_android', 'durable', 'basic_needs', 'long_lasting']
            ]
            
            # Add buy links for Indian platforms
            df['buy_links'] = [
                # Premium
                'https://www.flipkart.com/search?q=iphone+17+pro+max',
                'https://www.samsung.com/in/smartphones/galaxy-s25-ultra/',
                'https://www.amazon.in/s?k=oneplus+13+pro',
                'https://www.flipkart.com/search?q=google+pixel+10+pro',
                'https://www.mi.com/in/product/xiaomi-15-ultra/',
                'https://www.flipkart.com/search?q=vivo+x200+pro',
                'https://www.oppo.com/in/smartphones/find-x8-pro/',
                'https://www.asus.com/in/rog-phone-9/',
                'https://www.sony.co.in/xperia-1-vi/',
                'https://www.flipkart.com/search?q=nothing+phone+3+pro',
                'https://www.motorola.in/smartphones-motorola-edge-50-ultra/',
                'https://www.realme.com/in/realme-gt-5-pro',
                # Mid-range
                'https://www.oneplus.in/oneplus-13r',
                'https://www.samsung.com/in/smartphones/galaxy-a56/',
                'https://www.vivo.com/in/products/v31pro-plus',
                'https://www.mi.com/in/product/xiaomi-14t-pro/',
                'https://www.realme.com/in/realme-gt-5',
                'https://www.motorola.in/smartphones-motorola-edge-50-pro/',
                'https://www.flipkart.com/search?q=nothing+phone+3',
                'https://www.amazon.in/s?k=iqoo+13',
                'https://www.flipkart.com/search?q=poco+f7+pro',
                'https://www.oppo.com/in/smartphones/reno-12-pro/',
                'https://www.flipkart.com/search?q=google+pixel+9a',
                'https://www.samsung.com/in/smartphones/galaxy-s24-fe/',
                'https://www.mi.com/in/product/xiaomi-14-lite/',
                'https://www.realme.com/in/realme-12-pro-plus/',
                'https://www.vivo.com/in/products/t2-pro/',
                'https://www.infinixmobility.com/in/zero-30-ultra/',
                # Budget
                'https://www.samsung.com/in/smartphones/galaxy-m57/',
                'https://www.mi.com/in/product/redmi-note-14-pro-plus/',
                'https://www.realme.com/in/realme-narzo-80-pro',
                'https://www.flipkart.com/search?q=poco+x7+pro',
                'https://www.vivo.com/in/products/t3pro',
                'https://www.motorola.in/smartphones-motorola-g85-5g/',
                'https://www.tecno-mobile.in/products/camon-30-pro/',
                'https://www.infinixmobility.com/in/note-40-pro/',
                'https://www.realme.com/in/realme-12-lite/',
                'https://www.samsung.com/in/smartphones/galaxy-a25/',
                'https://www.mi.com/in/product/redmi-13/',
                'https://www.oppo.com/in/smartphones/a98/',
                'https://www.vivo.com/in/products/y100/',
                'https://www.motorola.in/smartphones-motorola-e50/',
                'https://www.nokia.com/phones/en_in/nokia-g50'
            ]
            
            # Add additional features
            df['5g_bands'] = [
                # Premium
                20, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16, 16,
                # Mid-Range
                16, 13, 13, 13, 13, 13, 13, 13, 13, 13, 8, 13, 13, 13, 13, 13,
                # Budget
                13, 13, 8, 13, 8, 8, 13, 13, 8, 8, 8, 8, 8, 8, 8
            ]
            
            df['warranty_months'] = [
                # Premium
                12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12,
                # Mid-Range
                12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12,
                # Budget
                12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12, 12
            ]
            
            print(f"DEBUG: Successfully loaded {len(df)} Indian market phones")
            print(f"DEBUG: Premium phones: {len(df[df['price'] > 80000])}")
            print(f"DEBUG: Mid-range phones: {len(df[(df['price'] >= 35000) & (df['price'] <= 80000)])}")
            print(f"DEBUG: Budget phones: {len(df[df['price'] < 35000])}")
            
            return df
            
        except Exception as e:
            print(f"ERROR loading phone data: {e}")
            import traceback
            traceback.print_exc()
            return pd.DataFrame()

# Initialize the enhanced database
phone_db = PhoneDatabase()

# Enhanced recommendation function with better categorization
def get_recommendations(preferences):
    try:
        print("=== STARTING ENHANCED RECOMMENDATION PROCESS ===")
        df = phone_db.df.copy()
        
        if df.empty:
            print("ERROR: Phone database is empty!")
            return []
        
        print(f"DEBUG: Enhanced dataset has {len(df)} phones")
        print(f"DEBUG: User preferences: {preferences}")
        
        # Enhanced use case mapping with more specific categories
        use_case_mapping = {
            'gaming': ['gaming', 'performance', 'esports', 'gaming_features', 'high_refresh_rate'],
            'photography': ['photography', 'camera_quality', 'portrait', 'ai_camera', 'videography'],
            'battery': ['battery', 'long_battery', 'fast_charging'],
            'business': ['business', 'productivity', 'multitasking', 'reliable'],
            'budget': ['value', 'budget_friendly', 'entry_level'],
            'premium': ['premium', 'status', 'flagship_feel'],
            'selfie': ['selfie', 'social_media', 'ai_beauty'],
            'student': ['value', 'daily_use', 'reliable', 'battery'],
            'travel': ['battery', 'camera_quality', 'reliable']
        }
        
        # Filter by use case with enhanced matching
        use_case = preferences.get('use_case', '')
        if use_case and use_case in use_case_mapping:
            initial_count = len(df)
            related_keywords = use_case_mapping[use_case]
            df = df[df['use_cases'].apply(lambda x: any(keyword in x for keyword in related_keywords) if isinstance(x, list) else False)]
            print(f"DEBUG: After use_case filter '{use_case}': {initial_count} -> {len(df)} phones")
        
        # Enhanced budget filtering with better ranges
        budget = preferences.get('budget', '')
        if budget == 'budget':
            initial_count = len(df)
            df = df[df['price'] < 35000]
            print(f"DEBUG: After budget filter 'budget': {initial_count} -> {len(df)} phones")
        elif budget == 'mid':
            initial_count = len(df)
            df = df[(df['price'] >= 35000) & (df['price'] <= 70000)]
            print(f"DEBUG: After budget filter 'mid': {initial_count} -> {len(df)} phones")
        elif budget == 'premium':
            initial_count = len(df)
            df = df[df['price'] > 70000]
            print(f"DEBUG: After budget filter 'premium': {initial_count} -> {len(df)} phones")
        
        # Enhanced storage filtering
        storage = preferences.get('storage', '')
        if storage == 'low':
            df = df[df['storage'] <= 128]
        elif storage == 'medium':
            df = df[(df['storage'] > 128) & (df['storage'] <= 256)]
        elif storage == 'high':
            df = df[df['storage'] > 256]
        
        # Enhanced display size filtering
        display_size = preferences.get('display_size', '')
        if display_size == 'compact':
            df = df[df['display_size'] < 6.3]
        elif display_size == 'medium':
            df = df[(df['display_size'] >= 6.3) & (df['display_size'] <= 6.7)]
        elif display_size == 'large':
            df = df[df['display_size'] > 6.7]
        
        # Enhanced brand preference with brand families
        brand_preference = preferences.get('brand_preference', '')
        brand_families = {
            'samsung': ['samsung'],
            'apple': ['apple'],
            'xiaomi': ['xiaomi', 'poco', 'redmi'],
            'oppo': ['oppo', 'realme', 'oneplus'],
            'vivo': ['vivo', 'iqoo'],
            'motorola': ['motorola'],
            'google': ['google']
        }
        
        if brand_preference and brand_preference.lower() in brand_families:
            initial_count = len(df)
            allowed_brands = brand_families[brand_preference.lower()]
            df = df[df['brand'].str.lower().isin(allowed_brands)]
            print(f"DEBUG: After brand family filter '{brand_preference}': {initial_count} -> {len(df)} phones")
        
        # Enhanced priority-based weighting
        camera_priority = preferences.get('camera_priority', 'medium')
        battery_priority = preferences.get('battery_priority', 'medium')
        performance_priority = preferences.get('performance_priority', 'medium')
        
        # More sophisticated weight calculation
        weights = np.array([0.33, 0.33, 0.34])  # Balanced default
        
        priority_map = {'low': 0.2, 'medium': 0.33, 'high': 0.5}
        
        camera_weight = priority_map.get(camera_priority, 0.33)
        battery_weight = priority_map.get(battery_priority, 0.33)
        performance_weight = priority_map.get(performance_priority, 0.34)
        
        # Normalize weights to sum to 1
        total = camera_weight + battery_weight + performance_weight
        weights = np.array([camera_weight/total, battery_weight/total, performance_weight/total])
        
        print(f"DEBUG: Using enhanced weights - Camera: {weights[0]:.2f}, Battery: {weights[1]:.2f}, Performance: {weights[2]:.2f}")
        
        # If no phones match all filters, use intelligent fallback
        if len(df) == 0:
            print("DEBUG: No phones found with strict filters, using intelligent fallback...")
            df = phone_db.df.copy()
            
            # Keep only the most important filters with relaxed constraints
            use_case = preferences.get('use_case', '')
            if use_case and use_case in use_case_mapping:
                related_keywords = use_case_mapping[use_case]
                df = df[df['use_cases'].apply(lambda x: any(keyword in x for keyword in related_keywords) if isinstance(x, list) else False)]
            
            budget = preferences.get('budget', '')
            if budget == 'budget':
                df = df[df['price'] < 40000]
            elif budget == 'mid':
                df = df[(df['price'] >= 30000) & (df['price'] <= 80000)]
            elif budget == 'premium':
                df = df[df['price'] > 60000]
        
        # Calculate enhanced custom score with popularity bonus
        if len(df) > 0:
            features = df[['camera_score', 'battery_score', 'performance_score']].values
            
            # Add popularity as a minor factor (10% weight)
            popularity_normalized = df['popularity_index'].values / 100
            enhanced_features = np.column_stack([features, popularity_normalized])
            
            enhanced_weights = np.append(weights * 0.9, 0.1)  # 90% for main features, 10% for popularity
            
            df['custom_score'] = np.dot(enhanced_features, enhanced_weights)
            
            # Add value for money score for budget-conscious users
            if budget in ['budget', 'mid']:
                value_score = (df['custom_score'] * 1000) / df['price']
                df['custom_score'] = df['custom_score'] * 0.8 + value_score * 0.2
            
            # Sort by custom score
            df = df.sort_values('custom_score', ascending=False)
        else:
            print("DEBUG: Still no phones found after intelligent fallback")
            return []
        
        # Get top recommendations (3-5 based on available options)
        max_recommendations = min(5, len(df))
        recommendations = df.head(max_recommendations)
        
        # Enhanced result formatting with more details
        result = []
        for _, phone_row in recommendations.iterrows():
            phone_dict = {}
            for column in phone_row.index:
                value = phone_row[column]
                
                # Convert numpy types and handle different data types
                if hasattr(value, 'item'):
                    phone_dict[column] = value.item()
                elif isinstance(value, (np.integer, np.floating)):
                    phone_dict[column] = int(value) if isinstance(value, np.integer) else float(value)
                elif column == 'use_cases' and hasattr(value, 'tolist'):
                    phone_dict[column] = value.tolist()
                else:
                    phone_dict[column] = value
            
            # Add enhanced formatted information
            if 'price' in phone_dict:
                phone_dict['price_inr'] = f"₹{phone_dict['price']:,}"
                phone_dict['price_category'] = 'Premium' if phone_dict['price'] > 70000 else 'Mid-Range' if phone_dict['price'] >= 35000 else 'Budget'
            
            # Add performance insights
            phone_dict['performance_insights'] = generate_performance_insights(phone_dict)
            
            result.append(phone_dict)
        
        print(f"DEBUG: Final recommendations: {[p['name'] for p in result]}")
        print("=== ENHANCED RECOMMENDATION PROCESS COMPLETED ===")
        return result
        
    except Exception as e:
        print(f"ERROR in get_recommendations: {str(e)}")
        import traceback
        traceback.print_exc()
        return []

def generate_performance_insights(phone_data):
    """Generate performance insights based on phone specifications"""
    insights = []
    
    # Camera insights
    if phone_data.get('camera_score', 0) >= 9:
        insights.append("Excellent camera for professional photography")
    elif phone_data.get('camera_score', 0) >= 7:
        insights.append("Great camera for daily use and social media")
    
    # Battery insights
    if phone_data.get('battery_capacity', 0) >= 5500:
        insights.append("Long-lasting battery for heavy usage")
    elif phone_data.get('battery_capacity', 0) >= 4500:
        insights.append("Good battery life for normal daily use")
    
    # Performance insights
    if phone_data.get('performance_score', 0) >= 9:
        insights.append("Flagship performance for gaming and multitasking")
    elif phone_data.get('performance_score', 0) >= 7:
        insights.append("Smooth performance for daily tasks and moderate gaming")
    
    # Charging insights
    if phone_data.get('charging_speed', 0) >= 65:
        insights.append("Super fast charging capability")
    elif phone_data.get('charging_speed', 0) >= 30:
        insights.append("Fast charging support")
    
    return insights

def analyze_phone_data(preferences):
    try:
        df = phone_db.df.copy()
        
        analysis = {
            'total_phones': len(df),
            'avg_price': f"₹{df['price'].mean():,.0f}",
            'price_range': [f"₹{df['price'].min():,}", f"₹{df['price'].max():,}"],
            'brand_distribution': df['brand'].value_counts().to_dict(),
            'top_performing': [],
            'year_note': 'All phones are 2025 latest models',
            'market_analysis': {
                'budget_phones': len(df[df['price'] < 35000]),
                'mid_range_phones': len(df[(df['price'] >= 35000) & (df['price'] <= 70000)]),
                'premium_phones': len(df[df['price'] > 70000]),
                'most_popular_brand': df['brand'].value_counts().index[0] if len(df) > 0 else 'N/A',
                'avg_camera_score': round(df['camera_score'].mean(), 1),
                'avg_battery_score': round(df['battery_score'].mean(), 1),
                'avg_performance_score': round(df['performance_score'].mean(), 1)
            },
            'price_segment_analysis': {
                'budget_avg_price': f"₹{df[df['price'] < 35000]['price'].mean():,.0f}",
                'mid_range_avg_price': f"₹{df[(df['price'] >= 35000) & (df['price'] <= 70000)]['price'].mean():,.0f}",
                'premium_avg_price': f"₹{df[df['price'] > 70000]['price'].mean():,.0f}"
            }
        }
        
        # Safely get top performers
        if len(df) > 0:
            top_phones = df.nlargest(5, 'overall_score')
            for _, phone in top_phones.iterrows():
                analysis['top_performing'].append({
                    'name': phone['name'],
                    'overall_score': float(phone['overall_score']),
                    'price': f"₹{phone['price']:,}",
                    'brand': phone['brand']
                })
        
        return analysis
    except Exception as e:
        print(f"ERROR in analyze_phone_data: {e}")
        return {}

def generate_comparison_chart(phone_names):
    try:
        df = phone_db.df
        phones_to_compare = df[df['name'].isin(phone_names)]
        
        if phones_to_compare.empty:
            return None
        
        # Create enhanced comparison chart
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(15, 12))
        fig.suptitle('Phone Comparison 2025 - Indian Market', fontsize=16, fontweight='bold')
        
        # Radar chart for performance comparison
        categories = ['Camera', 'Battery', 'Performance', 'Value', 'Popularity']
        
        for _, phone in phones_to_compare.iterrows():
            values = [
                float(phone['camera_score']),
                float(phone['battery_score']),
                float(phone['performance_score']),
                float(phone['overall_score'] / phone['price']) * 1000,
                float(phone['popularity_index']) / 10
            ]
            
            # Complete the radar chart by repeating first value
            values += values[:1]
            angles = np.linspace(0, 2*np.pi, len(categories) + 1, endpoint=True)
            
            ax1.plot(angles, values, 'o-', linewidth=2, label=phone['name'])
            ax1.fill(angles, values, alpha=0.25)
        
        ax1.set_xticks(angles[:-1])
        ax1.set_xticklabels(categories)
        ax1.set_ylim(0, 10)
        ax1.legend()
        ax1.set_title('Performance Radar Chart')
        
        # Price comparison bar chart
        names = phones_to_compare['name'].tolist()
        prices = phones_to_compare['price'].tolist()
        
        bars = ax2.bar(names, prices, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        ax2.set_title('Price Comparison (INR)')
        ax2.set_ylabel('Price (₹)')
        ax2.tick_params(axis='x', rotation=45)
        
        # Add value labels on bars
        for bar, price in zip(bars, prices):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'₹{price:,}', ha='center', va='bottom', rotation=0)
        
        # Specification comparison
        specs = ['Camera Score', 'Battery Score', 'Performance Score']
        spec_values = phones_to_compare[['camera_score', 'battery_score', 'performance_score']].values.T
        
        x = np.arange(len(specs))
        width = 0.8 / len(phone_names)
        
        for i, (name, values) in enumerate(zip(names, spec_values.T)):
            ax3.bar(x + i * width, values, width, label=name)
        
        ax3.set_ylabel('Scores')
        ax3.set_title('Specification Comparison')
        ax3.set_xticks(x + width * (len(phone_names) - 1) / 2)
        ax3.set_xticklabels(specs)
        ax3.legend()
        
        # Value for money scatter plot
        value_scores = (phones_to_compare['overall_score'] * 1000) / phones_to_compare['price']
        ax4.scatter(phones_to_compare['price'], phones_to_compare['overall_score'], 
                   s=phones_to_compare['popularity_index']*2, alpha=0.6)
        
        for i, (name, price, score) in enumerate(zip(names, prices, phones_to_compare['overall_score'])):
            ax4.annotate(name, (price, score), xytext=(5, 5), textcoords='offset points')
        
        ax4.set_xlabel('Price (₹)')
        ax4.set_ylabel('Overall Score')
        ax4.set_title('Value for Money Analysis')
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        # Save to bytes
        img = BytesIO()
        plt.savefig(img, format='png', bbox_inches='tight', dpi=100, facecolor='#f8f9fa')
        img.seek(0)
        plt.close()
        
        # Encode to base64
        img_base64 = base64.b64encode(img.getvalue()).decode()
        
        return {'chart': f'data:image/png;base64,{img_base64}'}
    
    except Exception as e:
        print(f"Error generating enhanced chart: {e}")
        return None
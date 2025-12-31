import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
from io import BytesIO
import base64
from sklearn.preprocessing import StandardScaler
from sklearn.cluster import KMeans
from sklearn.decomposition import PCA
import warnings
warnings.filterwarnings('ignore')

plt.switch_backend('Agg')

class PhoneAnalyzer:
    def __init__(self):
        from phone_data import phone_db
        self.df = phone_db.df.copy()
        self.setup_plot_style()
    
    def setup_plot_style(self):
        plt.style.use('dark_background')
        sns.set_palette("husl")
    
    def get_comprehensive_analysis(self, recommendations, preferences):
        """Get comprehensive analysis including market trends and insights"""
        insights = {
            'price_analysis': self.analyze_price_distribution(recommendations),
            'feature_correlation': self.get_feature_correlations(),
            'market_position': self.analyze_market_position(recommendations),
            'trend_analysis': self.analyze_trends(preferences),
            'brand_analysis': self.analyze_brand_performance(),
            'value_analysis': self.analyze_value_proposition(recommendations),
            'segment_analysis': self.analyze_market_segments()
        }
        return insights
    
    def analyze_price_distribution(self, recommendations):
        """Enhanced price distribution analysis"""
        if not recommendations:
            return {}
        
        rec_prices = [phone['price'] for phone in recommendations]
        market_avg = self.df['price'].mean()
        market_std = self.df['price'].std()
        
        # Price segment analysis
        budget_count = len(self.df[self.df['price'] < 35000])
        mid_count = len(self.df[(self.df['price'] >= 35000) & (self.df['price'] <= 70000)])
        premium_count = len(self.df[self.df['price'] > 70000])
        
        analysis = {
            'recommendation_avg_price': np.mean(rec_prices),
            'market_avg_price': market_avg,
            'price_efficiency': (market_avg - np.mean(rec_prices)) / market_std if market_std > 0 else 0,
            'price_range': f"₹{min(rec_prices):,} - ₹{max(rec_prices):,}",
            'market_segments': {
                'budget': budget_count,
                'mid_range': mid_count,
                'premium': premium_count
            },
            'recommendation_count': len(recommendations)
        }
        
        # Create enhanced price distribution chart
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 5))
        
        # Price distribution histogram
        price_bins = [0, 25000, 50000, 75000, 100000, 125000, 150000]
        ax1.hist(self.df['price'], bins=price_bins, alpha=0.7, label='Market', color='#6C63FF', edgecolor='black')
        
        # Add recommendation markers
        for i, price in enumerate(rec_prices):
            ax1.axvline(price, color='red', linestyle='--', alpha=0.7, 
                       label=f'Rec {i+1}' if i == 0 else "")
        
        ax1.set_xlabel('Price (₹)')
        ax1.set_ylabel('Number of Phones')
        ax1.set_title('Price Distribution - Indian Market 2025')
        ax1.legend()
        ax1.grid(True, alpha=0.3)
        
        # Price vs Overall Score scatter
        colors = ['green' if price < 35000 else 'orange' if price <= 70000 else 'red' 
                 for price in self.df['price']]
        scatter = ax2.scatter(self.df['price'], self.df['overall_score'], 
                             c=colors, alpha=0.6, s=50)
        
        # Highlight recommendations
        rec_names = [phone['name'] for phone in recommendations]
        rec_data = self.df[self.df['name'].isin(rec_names)]
        ax2.scatter(rec_data['price'], rec_data['overall_score'], 
                   color='yellow', s=100, edgecolors='black', linewidth=2, label='Your Picks')
        
        ax2.set_xlabel('Price (₹)')
        ax2.set_ylabel('Overall Score')
        ax2.set_title('Price vs Overall Performance')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        # Add segment labels
        ax2.text(15000, 9, 'Budget', fontsize=10, color='green', ha='center')
        ax2.text(52500, 9, 'Mid-Range', fontsize=10, color='orange', ha='center')
        ax2.text(100000, 9, 'Premium', fontsize=10, color='red', ha='center')
        
        plt.tight_layout()
        
        img = self.fig_to_base64(fig)
        analysis['price_chart'] = img
        
        return analysis
    
    def get_feature_correlations(self):
        """Enhanced correlation analysis with more features"""
        numeric_cols = ['price', 'camera_score', 'battery_score', 'performance_score', 
                       'display_size', 'storage', 'ram', 'battery_capacity', 
                       'refresh_rate', 'charging_speed', 'popularity_index', 'overall_score']
        
        corr_matrix = self.df[numeric_cols].corr()
        
        # Create enhanced correlation heatmap
        fig, ax = plt.subplots(figsize=(12, 8))
        mask = np.triu(np.ones_like(corr_matrix, dtype=bool))
        sns.heatmap(corr_matrix, annot=True, cmap='RdYlBu', center=0, ax=ax,
                   mask=mask, fmt='.2f', cbar_kws={'shrink': 0.8})
        ax.set_title('Feature Correlation Matrix - Indian Smartphones 2025', fontsize=14, pad=20)
        
        img = self.fig_to_base64(fig)
        
        # Get top positive and negative correlations
        corr_pairs = []
        for i in range(len(corr_matrix.columns)):
            for j in range(i+1, len(corr_matrix.columns)):
                if abs(corr_matrix.iloc[i, j]) > 0.3:  # Filter weak correlations
                    corr_pairs.append({
                        'features': f"{corr_matrix.columns[i]} ↔ {corr_matrix.columns[j]}",
                        'correlation': round(corr_matrix.iloc[i, j], 3),
                        'type': 'Positive' if corr_matrix.iloc[i, j] > 0 else 'Negative'
                    })
        
        corr_pairs.sort(key=lambda x: abs(x['correlation']), reverse=True)
        
        return {
            'heatmap': img,
            'top_correlations': corr_pairs[:8],
            'key_insights': self.generate_correlation_insights(corr_matrix)
        }
    
    def generate_correlation_insights(self, corr_matrix):
        """Generate insights from correlation matrix"""
        insights = []
        
        # Price correlations
        if corr_matrix.loc['price', 'performance_score'] > 0.7:
            insights.append("Strong correlation between price and performance scores")
        if corr_matrix.loc['price', 'camera_score'] > 0.6:
            insights.append("Higher price generally means better camera quality")
        
        # Battery insights
        if corr_matrix.loc['battery_capacity', 'battery_score'] > 0.5:
            insights.append("Battery capacity moderately correlates with battery score")
        
        # Popularity insights
        if corr_matrix.loc['price', 'popularity_index'] < 0:
            insights.append("Expensive phones tend to have lower popularity scores")
        
        return insights
    
    def analyze_market_position(self, recommendations):
        """Enhanced market position analysis with PCA"""
        if not recommendations:
            return {}
        
        # Use more features for clustering
        features = ['price', 'camera_score', 'battery_score', 'performance_score', 
                   'display_size', 'ram', 'battery_capacity']
        X = self.df[features]
        
        # Standardize features
        scaler = StandardScaler()
        X_scaled = scaler.fit_transform(X)
        
        # Apply K-means with optimal cluster selection
        optimal_clusters = min(5, len(X_scaled) // 10)
        kmeans = KMeans(n_clusters=optimal_clusters, random_state=42, n_init=10)
        clusters = kmeans.fit_predict(X_scaled)
        self.df['cluster'] = clusters
        
        # Apply PCA for visualization
        pca = PCA(n_components=2)
        X_pca = pca.fit_transform(X_scaled)
        
        # Find which cluster recommendations belong to
        rec_clusters = []
        rec_indices = []
        for phone in recommendations:
            phone_data = self.df[self.df['name'] == phone['name']]
            if not phone_data.empty:
                rec_clusters.append(phone_data['cluster'].iloc[0])
                rec_indices.append(phone_data.index[0])
        
        # Create enhanced cluster visualization
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # PCA scatter plot
        scatter = ax1.scatter(X_pca[:, 0], X_pca[:, 1], c=clusters, cmap='viridis', 
                             alpha=0.6, s=50)
        
        # Highlight recommendations
        for idx in rec_indices:
            ax1.scatter(X_pca[idx, 0], X_pca[idx, 1], color='red', s=200,
                       edgecolors='yellow', linewidth=3, marker='*', label='Your Picks')
        
        ax1.set_xlabel(f'PC1 ({pca.explained_variance_ratio_[0]:.1%} variance)')
        ax1.set_ylabel(f'PC2 ({pca.explained_variance_ratio_[1]:.1%} variance)')
        ax1.set_title('Market Segments (PCA Visualization)')
        ax1.legend()
        
        # Cluster characteristics
        cluster_stats = []
        for cluster_id in range(optimal_clusters):
            cluster_data = self.df[self.df['cluster'] == cluster_id]
            stats = {
                'cluster': cluster_id,
                'size': len(cluster_data),
                'avg_price': cluster_data['price'].mean(),
                'avg_score': cluster_data['overall_score'].mean(),
                'main_brands': cluster_data['brand'].value_counts().index[:3].tolist()
            }
            cluster_stats.append(stats)
        
        # Bar chart of cluster average prices
        clusters_ordered = sorted(cluster_stats, key=lambda x: x['avg_price'])
        cluster_labels = [f"Cluster {s['cluster']}" for s in clusters_ordered]
        cluster_prices = [s['avg_price'] for s in clusters_ordered]
        
        bars = ax2.bar(cluster_labels, cluster_prices, color=['#FF6B6B', '#4ECDC4', '#45B7D1', '#96CEB4', '#FFEAA7'])
        ax2.set_ylabel('Average Price (₹)')
        ax2.set_title('Average Price by Market Segment')
        ax2.tick_params(axis='x', rotation=45)
        
        # Add value labels on bars
        for bar, price in zip(bars, cluster_prices):
            height = bar.get_height()
            ax2.text(bar.get_x() + bar.get_width()/2., height,
                    f'₹{price:,.0f}', ha='center', va='bottom')
        
        plt.tight_layout()
        img = self.fig_to_base64(fig)
        
        # Find dominant cluster for recommendations
        if rec_clusters:
            dominant_cluster = max(set(rec_clusters), key=rec_clusters.count)
            cluster_info = next((s for s in cluster_stats if s['cluster'] == dominant_cluster), None)
        else:
            cluster_info = None
        
        return {
            'market_segments': optimal_clusters,
            'your_segment': f"Segment {dominant_cluster}" if rec_clusters else "N/A",
            'segment_description': self.describe_cluster(cluster_info) if cluster_info else "N/A",
            'cluster_chart': img,
            'segment_stats': cluster_stats
        }
    
    def describe_cluster(self, cluster_info):
        """Generate description for a cluster"""
        if cluster_info['avg_price'] < 35000:
            return "Budget-focused segment with value-oriented phones"
        elif cluster_info['avg_price'] <= 70000:
            return "Mid-range segment balancing performance and price"
        else:
            return "Premium segment with high-end features and performance"
    
    def analyze_trends(self, preferences):
        """Enhanced trend analysis with multiple dimensions"""
        budget = preferences.get('budget', '')
        use_case = preferences.get('use_case', '')
        
        if budget == 'premium':
            trend_data = self.df[self.df['price'] > 70000]
            trend_msg = "2025 Premium Trend: AI-powered cameras, foldable displays, and enterprise features"
        elif budget == 'mid':
            trend_data = self.df[(self.df['price'] >= 35000) & (self.df['price'] <= 70000)]
            trend_msg = "2025 Mid-Range Trend: Flagship processors, 120Hz displays, and premium cameras at 40-60% cost"
        else:
            trend_data = self.df[self.df['price'] < 35000]
            trend_msg = "2025 Budget Trend: 5G becoming standard, improved camera systems, and faster charging"
        
        # Use case specific trends
        if use_case == 'gaming':
            trend_msg += " | Gaming Focus: High refresh rates and cooling systems"
        elif use_case == 'photography':
            trend_msg += " | Camera Focus: Multi-lens systems and computational photography"
        elif use_case == 'battery':
            trend_msg += " | Battery Focus: Large batteries with smart optimization"
        
        # Create comprehensive trend analysis
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Price vs Performance by Brand
        brands = trend_data['brand'].unique()
        colors = plt.cm.Set3(np.linspace(0, 1, len(brands)))
        
        for i, brand in enumerate(brands):
            brand_data = trend_data[trend_data['brand'] == brand]
            ax1.scatter(brand_data['price'], brand_data['performance_score'], 
                       color=colors[i], label=brand, alpha=0.7, s=60)
        
        ax1.set_xlabel('Price (₹)')
        ax1.set_ylabel('Performance Score')
        ax1.set_title(f'Price vs Performance - {budget.capitalize()} Segment')
        ax1.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        ax1.grid(True, alpha=0.3)
        
        # Feature distribution
        features = ['camera_score', 'battery_score', 'performance_score']
        feature_data = [trend_data[feature] for feature in features]
        
        box_plot = ax2.boxplot(feature_data, labels=features, patch_artist=True)
        colors = ['#FF9999', '#99FF99', '#9999FF']
        for patch, color in zip(box_plot['boxes'], colors):
            patch.set_facecolor(color)
        
        ax2.set_ylabel('Score')
        ax2.set_title('Feature Score Distribution')
        ax2.grid(True, alpha=0.3)
        
        # Brand market share
        brand_counts = trend_data['brand'].value_counts()
        wedges, texts, autotexts = ax3.pie(brand_counts.values, labels=brand_counts.index, 
                                          autopct='%1.1f%%', startangle=90,
                                          colors=sns.color_palette("husl", len(brand_counts)))
        ax3.set_title('Brand Market Share in Segment')
        
        # Charging speed vs battery capacity
        scatter = ax4.scatter(trend_data['battery_capacity'], trend_data['charging_speed'],
                            c=trend_data['price'], cmap='viridis', alpha=0.7, s=60)
        ax4.set_xlabel('Battery Capacity (mAh)')
        ax4.set_ylabel('Charging Speed (W)')
        ax4.set_title('Battery vs Charging Speed (Color: Price)')
        plt.colorbar(scatter, ax=ax4)
        ax4.grid(True, alpha=0.3)
        
        plt.tight_layout()
        img = self.fig_to_base64(fig)
        
        return {
            'trend_message': trend_msg,
            'segment_size': len(trend_data),
            'avg_segment_price': f"₹{trend_data['price'].mean():,.0f}",
            'top_brands': brand_counts.index[:3].tolist(),
            'trend_chart': img
        }
    
    def analyze_brand_performance(self):
        """Analyze brand performance across different metrics"""
        brand_stats = self.df.groupby('brand').agg({
            'price': ['mean', 'count'],
            'overall_score': 'mean',
            'camera_score': 'mean',
            'performance_score': 'mean',
            'popularity_index': 'mean'
        }).round(2)
        
        brand_stats.columns = ['avg_price', 'model_count', 'avg_overall', 
                              'avg_camera', 'avg_performance', 'avg_popularity']
        brand_stats = brand_stats.sort_values('avg_overall', ascending=False)
        
        # Create brand comparison chart
        fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(2, 2, figsize=(16, 12))
        
        # Brand ranking by overall score
        brands = brand_stats.index
        y_pos = np.arange(len(brands))
        
        ax1.barh(y_pos, brand_stats['avg_overall'], color='skyblue')
        ax1.set_yticks(y_pos)
        ax1.set_yticklabels(brands)
        ax1.set_xlabel('Average Overall Score')
        ax1.set_title('Brand Ranking by Overall Performance')
        ax1.invert_yaxis()
        
        # Price vs Performance by Brand
        ax2.scatter(brand_stats['avg_price'], brand_stats['avg_overall'], s=100, alpha=0.7)
        for i, brand in enumerate(brands):
            ax2.annotate(brand, (brand_stats['avg_price'].iloc[i], brand_stats['avg_overall'].iloc[i]),
                        xytext=(5, 5), textcoords='offset points', fontsize=8)
        
        ax2.set_xlabel('Average Price (₹)')
        ax2.set_ylabel('Average Overall Score')
        ax2.set_title('Price vs Performance by Brand')
        ax2.grid(True, alpha=0.3)
        
        # Model count by brand
        ax3.bar(brands, brand_stats['model_count'], color='lightgreen')
        ax3.set_xlabel('Brand')
        ax3.set_ylabel('Number of Models')
        ax3.set_title('Model Count by Brand')
        ax3.tick_params(axis='x', rotation=45)
        
        # Feature comparison radar chart (top 5 brands)
        top_brands = brand_stats.head(5)
        features = ['avg_camera', 'avg_performance', 'avg_popularity']
        feature_labels = ['Camera', 'Performance', 'Popularity']
        
        angles = np.linspace(0, 2*np.pi, len(features), endpoint=False).tolist()
        angles += angles[:1]  # Complete the circle
        
        for brand in top_brands.index:
            values = top_brands.loc[brand, features].tolist()
            values += values[:1]  # Complete the circle
            ax4.plot(angles, values, 'o-', linewidth=2, label=brand)
            ax4.fill(angles, values, alpha=0.1)
        
        ax4.set_xticks(angles[:-1])
        ax4.set_xticklabels(feature_labels)
        ax4.set_ylim(0, 10)
        ax4.set_title('Top 5 Brands - Feature Comparison')
        ax4.legend(bbox_to_anchor=(1.05, 1), loc='upper left')
        
        plt.tight_layout()
        img = self.fig_to_base64(fig)
        
        return {
            'brand_ranking': brand_stats.reset_index().to_dict('records'),
            'top_performing_brand': brand_stats.index[0],
            'best_value_brand': self.find_best_value_brand(brand_stats),
            'brand_chart': img
        }
    
    def find_best_value_brand(self, brand_stats):
        """Find brand with best value (performance per rupee)"""
        brand_stats['value_score'] = brand_stats['avg_overall'] / (brand_stats['avg_price'] / 1000)
        return brand_stats.nlargest(1, 'value_score').index[0]
    
    def analyze_value_proposition(self, recommendations):
        """Analyze value for money of recommendations"""
        if not recommendations:
            return {}
        
        # Calculate value score (performance per rupee)
        self.df['value_score'] = (self.df['overall_score'] * 100) / self.df['price']
        
        rec_names = [phone['name'] for phone in recommendations]
        rec_data = self.df[self.df['name'].isin(rec_names)].copy()
        rec_data['value_rank'] = rec_data['value_score'].rank(ascending=False)
        
        # Create value analysis visualization
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(15, 6))
        
        # Value score comparison
        y_pos = np.arange(len(rec_data))
        bars = ax1.barh(y_pos, rec_data['value_score'], color=['green' if score > 2 else 'orange' for score in rec_data['value_score']])
        ax1.set_yticks(y_pos)
        ax1.set_yticklabels(rec_data['name'])
        ax1.set_xlabel('Value Score (Higher is Better)')
        ax1.set_title('Value for Money - Your Recommendations')
        ax1.invert_yaxis()
        
        # Add value score labels
        for i, bar in enumerate(bars):
            width = bar.get_width()
            ax1.text(width + 0.1, bar.get_y() + bar.get_height()/2, 
                    f'{width:.2f}', ha='left', va='center')
        
        # Price vs Value scatter for market context
        market_scatter = ax2.scatter(self.df['price'], self.df['value_score'], 
                                    alpha=0.5, c='gray', label='Market')
        rec_scatter = ax2.scatter(rec_data['price'], rec_data['value_score'], 
                                 color='red', s=100, edgecolors='black', 
                                 linewidth=2, label='Your Picks')
        
        # Add trend line
        z = np.polyfit(self.df['price'], self.df['value_score'], 1)
        p = np.poly1d(z)
        ax2.plot(self.df['price'], p(self.df['price']), "r--", alpha=0.8)
        
        ax2.set_xlabel('Price (₹)')
        ax2.set_ylabel('Value Score')
        ax2.set_title('Market Value Analysis')
        ax2.legend()
        ax2.grid(True, alpha=0.3)
        
        plt.tight_layout()
        img = self.fig_to_base64(fig)
        
        return {
            'value_chart': img,
            'recommendation_value': rec_data[['name', 'value_score', 'value_rank']].to_dict('records'),
            'best_value_pick': rec_data.loc[rec_data['value_score'].idxmax(), 'name'] if not rec_data.empty else "N/A"
        }
    
    def analyze_market_segments(self):
        """Analyze different market segments and their characteristics"""
        segments = {
            'budget': self.df[self.df['price'] < 35000],
            'mid_range': self.df[(self.df['price'] >= 35000) & (self.df['price'] <= 70000)],
            'premium': self.df[self.df['price'] > 70000]
        }
        
        segment_stats = {}
        for segment_name, segment_data in segments.items():
            if len(segment_data) > 0:
                segment_stats[segment_name] = {
                    'phone_count': len(segment_data),
                    'avg_price': segment_data['price'].mean(),
                    'avg_overall_score': segment_data['overall_score'].mean(),
                    'top_brands': segment_data['brand'].value_counts().index[:3].tolist(),
                    'avg_camera': segment_data['camera_score'].mean(),
                    'avg_battery': segment_data['battery_score'].mean(),
                    'avg_performance': segment_data['performance_score'].mean()
                }
        
        # Create segment comparison chart
        fig, axes = plt.subplots(2, 3, figsize=(18, 10))
        axes = axes.flatten()
        
        metrics = ['avg_price', 'avg_overall_score', 'avg_camera', 'avg_battery', 'avg_performance', 'phone_count']
        metric_labels = ['Avg Price (₹)', 'Overall Score', 'Camera Score', 'Battery Score', 'Performance Score', 'Phone Count']
        
        for i, (metric, label) in enumerate(zip(metrics, metric_labels)):
            values = [stats[metric] for stats in segment_stats.values()]
            segments = list(segment_stats.keys())
            
            bars = axes[i].bar(segments, values, color=['#FF6B6B', '#4ECDC4', '#45B7D1'])
            axes[i].set_title(f'{label} by Segment')
            axes[i].tick_params(axis='x', rotation=45)
            
            # Add value labels on bars
            for bar, value in zip(bars, values):
                height = bar.get_height()
                if metric == 'avg_price':
                    axes[i].text(bar.get_x() + bar.get_width()/2., height,
                               f'₹{value:,.0f}', ha='center', va='bottom')
                else:
                    axes[i].text(bar.get_x() + bar.get_width()/2., height,
                               f'{value:.1f}', ha='center', va='bottom')
        
        plt.tight_layout()
        img = self.fig_to_base64(fig)
        
        return {
            'segment_stats': segment_stats,
            'segment_chart': img,
            'total_market_size': len(self.df),
            'market_insights': self.generate_market_insights(segment_stats)
        }
    
    def generate_market_insights(self, segment_stats):
        """Generate insights about the smartphone market"""
        insights = []
        
        budget_ratio = segment_stats['budget']['phone_count'] / len(self.df)
        mid_ratio = segment_stats['mid_range']['phone_count'] / len(self.df)
        
        if budget_ratio > 0.4:
            insights.append("Market is budget-heavy, indicating strong price sensitivity")
        if mid_ratio > 0.4:
            insights.append("Strong mid-range segment shows demand for balanced features")
        
        # Performance insights
        if segment_stats['premium']['avg_performance'] - segment_stats['mid_range']['avg_performance'] < 1.5:
            insights.append("Mid-range phones closing performance gap with premium segment")
        
        return insights
    
    def fig_to_base64(self, fig):
        """Convert matplotlib figure to base64 string"""
        img = BytesIO()
        fig.savefig(img, format='png', bbox_inches='tight', dpi=100, 
                   facecolor='#1F2232', edgecolor='none')
        img.seek(0)
        plt.close(fig)
        return base64.b64encode(img.getvalue()).decode()
    
    def generate_executive_summary(self, recommendations, preferences):
        """Generate an executive summary of the analysis"""
        analysis = self.get_comprehensive_analysis(recommendations, preferences)
        
        summary = {
            'market_overview': f"Analyzed {len(self.df)} smartphones across {len(self.df['brand'].unique())} brands",
            'recommendation_summary': f"Found {len(recommendations)} phones matching your preferences",
            'key_insights': [],
            'best_value': analysis.get('value_analysis', {}).get('best_value_pick', 'N/A'),
            'market_trend': analysis.get('trend_analysis', {}).get('trend_message', '')
        }
        
        # Add key insights
        if analysis.get('price_analysis'):
            price_eff = analysis['price_analysis'].get('price_efficiency', 0)
            if price_eff > 0:
                summary['key_insights'].append("Your selections show good price efficiency")
        
        if analysis.get('market_position'):
            summary['key_insights'].append(f"Your phones belong to {analysis['market_position']['your_segment']}")
        
        return summary
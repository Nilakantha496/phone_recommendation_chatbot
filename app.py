from flask import Flask, render_template, request, jsonify
from phone_data import get_recommendations, analyze_phone_data, generate_comparison_chart
import traceback
import sys

app = Flask(__name__)

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/recommend', methods=['POST'])
def recommend():
    try:
        print("=== RECOMMENDATION REQUEST RECEIVED ===")
        data = request.json
        print(f"Received data: {data}")
        
        if not data:
            return jsonify({'error': 'No data received'}), 400
        
        user_preferences = {
            'use_case': data.get('use_case', ''),
            'budget': data.get('budget', ''),
            'camera_priority': data.get('camera_priority', ''),
            'battery_priority': data.get('battery_priority', ''),
            'performance_priority': data.get('performance_priority', ''),
            'brand_preference': data.get('brand_preference', ''),
            'storage': data.get('storage', ''),
            'display_size': data.get('display_size', '')
        }
        
        print(f"Processing preferences: {user_preferences}")
        
        recommendations = get_recommendations(user_preferences)
        print(f"Got {len(recommendations)} recommendations")
        
        # Add data analysis insights
        analysis_insights = analyze_phone_data(user_preferences)
        
        response = {
            'recommendations': recommendations,
            'analysis': analysis_insights
        }
        
        print("=== SENDING SUCCESS RESPONSE ===")
        return jsonify(response)
        
    except Exception as e:
        print("ERROR in /recommend route:")
        print(traceback.format_exc())
        return jsonify({'error': 'Internal server error'}), 500

@app.route('/comparison_chart')
def comparison_chart():
    try:
        phone_names = request.args.get('phones', '').split(',')
        chart_data = generate_comparison_chart(phone_names)
        return jsonify(chart_data if chart_data else {'error': 'No chart data'})
    except Exception as e:
        return jsonify({'error': str(e)}), 500

if __name__ == '__main__':
    print("Starting Phone Recommendation Chatbot...")
    app.run(debug=True, port=5000)
from phone_data import get_recommendations

# Test basic recommendation
test_preferences = {
    'use_case': 'gaming',
    'budget': 'mid',
    'camera_priority': 'medium',
    'battery_priority': 'high',
    'performance_priority': 'high'
}

print("Testing recommendation system...")
result = get_recommendations(test_preferences)
print(f"Result: {result}")
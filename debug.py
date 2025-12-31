# debug.py - Test the recommendation system
from phone_data import get_recommendations

# Test different scenarios
test_cases = [
    {
        'name': 'Gaming on a budget',
        'preferences': {
            'use_case': 'gaming',
            'budget': 'budget',
            'performance_priority': 'high'
        }
    },
    {
        'name': 'Photography premium',
        'preferences': {
            'use_case': 'photography',
            'budget': 'premium',
            'camera_priority': 'high'
        }
    },
    {
        'name': 'Vivo phones for photography',
        'preferences': {
            'use_case': 'photography',
            'brand_preference': 'Vivo'
        }
    }
]

print("Testing recommendation system...")
for test in test_cases:
    print(f"\n--- {test['name']} ---")
    print(f"Preferences: {test['preferences']}")
    recommendations = get_recommendations(test['preferences'])
    print(f"Found {len(recommendations)} recommendations:")
    for phone in recommendations:
        print(f"  - {phone['name']} (${phone['price']}) - Camera: {phone['camera_score']}/10")

print("\nDebug completed!")
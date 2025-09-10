"""
Disease information and fertilizer recommendation database
"""

# Disease information database
DISEASE_DATABASE = {
    'Healthy': {
        'name': 'Healthy Plant',
        'description': 'Your plant appears to be healthy with no visible signs of disease.',
        'symptoms': 'Vibrant green color, firm leaves, normal growth pattern.',
        'causes': 'Good plant care, adequate nutrition, proper watering.',
        'prevention': 'Continue current care routine. Monitor regularly for any changes.',
        'severity': 'None'
    },
    
    'Bacterial Leaf Spot': {
        'name': 'Bacterial Leaf Spot',
        'description': 'A bacterial infection causing dark spots with yellow halos on leaves.',
        'symptoms': 'Dark brown or black spots surrounded by yellow rings, leaf yellowing, possible leaf drop.',
        'causes': 'Wet conditions, poor air circulation, contaminated tools, overhead watering.',
        'prevention': 'Improve air circulation, avoid overhead watering, sanitize tools, remove affected leaves.',
        'severity': 'Moderate'
    },
    
    'Fungal Leaf Spot': {
        'name': 'Fungal Leaf Spot',
        'description': 'Fungal infection causing circular spots on leaves with various colors.',
        'symptoms': 'Circular brown, black, or gray spots, sometimes with concentric rings, yellowing leaves.',
        'causes': 'High humidity, poor air circulation, wet leaves, contaminated soil.',
        'prevention': 'Ensure good drainage, improve air flow, water at soil level, apply preventive fungicides.',
        'severity': 'Moderate'
    },
    
    'Nutrient Deficiency': {
        'name': 'Nutrient Deficiency',
        'description': 'Plant lacking essential nutrients, commonly nitrogen, phosphorus, or potassium.',
        'symptoms': 'Yellowing leaves, stunted growth, poor fruit/flower development, leaf discoloration.',
        'causes': 'Poor soil nutrition, improper pH, over-watering, root damage.',
        'prevention': 'Regular soil testing, balanced fertilization, proper pH management, adequate drainage.',
        'severity': 'Mild to Moderate'
    },
    
    'Viral Disease': {
        'name': 'Viral Disease',
        'description': 'Viral infection causing various symptoms including mosaic patterns and deformation.',
        'symptoms': 'Mosaic patterns on leaves, leaf curling, stunted growth, unusual coloration.',
        'causes': 'Insect vectors (aphids, whiteflies), contaminated tools, infected plant material.',
        'prevention': 'Control insect vectors, use virus-free planting material, sanitize tools, remove infected plants.',
        'severity': 'Severe'
    },
    
    'Powdery Mildew': {
        'name': 'Powdery Mildew',
        'description': 'Fungal disease creating white powdery coating on leaf surfaces.',
        'symptoms': 'White powdery spots on leaves, yellowing, leaf distortion, reduced growth.',
        'causes': 'High humidity with dry conditions, poor air circulation, overcrowding.',
        'prevention': 'Improve air circulation, reduce humidity, proper plant spacing, resistant varieties.',
        'severity': 'Moderate'
    },
    
    'Rust Disease': {
        'name': 'Rust Disease',
        'description': 'Fungal disease causing orange to reddish-brown pustules on leaves.',
        'symptoms': 'Orange, red, or brown pustules on leaf undersides, yellowing, premature leaf drop.',
        'causes': 'High humidity, wet conditions, poor air circulation, susceptible varieties.',
        'prevention': 'Improve air circulation, avoid overhead watering, resistant varieties, copper-based fungicides.',
        'severity': 'Moderate to Severe'
    },
    
    'Blight': {
        'name': 'Blight',
        'description': 'Rapid-spreading disease causing widespread leaf and stem death.',
        'symptoms': 'Rapid browning and death of leaves, dark lesions on stems, plant collapse.',
        'causes': 'Wet conditions, high humidity, poor drainage, contaminated soil.',
        'prevention': 'Improve drainage, reduce humidity, proper plant spacing, resistant varieties.',
        'severity': 'Severe'
    }
}

# Fertilizer recommendation database
FERTILIZER_RECOMMENDATIONS = {
    'Healthy Plant': {
        'fertilizer': 'Balanced NPK (10-10-10) or organic compost',
        'application': 'Apply according to package directions every 4-6 weeks during growing season',
        'frequency': 'Monthly during active growth',
        'additional_care': 'Continue regular watering and monitor for any changes. Maintain good soil drainage.'
    },
    
    'Bacterial Leaf Spot': {
        'fertilizer': 'Low nitrogen fertilizer (5-10-10) + Copper-based bactericide',
        'application': 'Reduce nitrogen to slow bacterial growth. Apply copper spray every 7-10 days',
        'frequency': 'Weekly copper treatments for 3-4 weeks, then monthly fertilizer',
        'additional_care': 'Remove affected leaves, improve air circulation, avoid overhead watering. Disinfect tools.'
    },
    
    'Fungal Leaf Spot': {
        'fertilizer': 'Balanced fertilizer (8-8-8) + Fungicide treatment',
        'application': 'Apply systemic fungicide first, then balanced fertilizer to support recovery',
        'frequency': 'Fungicide every 7-14 days until controlled, fertilizer monthly',
        'additional_care': 'Improve drainage, increase air circulation, remove affected plant debris.'
    },
    
    'Nutrient Deficiency': {
        'fertilizer': 'Complete fertilizer (20-20-20) or targeted nutrient supplement',
        'application': 'Apply immediately and follow with regular feeding schedule',
        'frequency': 'Bi-weekly for first month, then monthly maintenance',
        'additional_care': 'Test soil pH (should be 6.0-7.0), improve soil drainage, consider slow-release fertilizer.'
    },
    
    'Viral Disease': {
        'fertilizer': 'Low nitrogen organic fertilizer + immune booster',
        'application': 'Support plant health with gentle organic nutrition',
        'frequency': 'Monthly light feeding to avoid stress',
        'additional_care': 'Remove infected plants, control insect vectors, use resistant varieties for replanting.'
    },
    
    'Powdery Mildew': {
        'fertilizer': 'Potassium-rich fertilizer (5-10-15) + anti-fungal treatment',
        'application': 'Boost potassium for disease resistance, reduce nitrogen',
        'frequency': 'Bi-weekly potassium supplements, monthly balanced fertilizer',
        'additional_care': 'Improve air circulation, reduce humidity, prune for better airflow.'
    },
    
    'Rust Disease': {
        'fertilizer': 'Balanced NPK (8-8-8) + copper fungicide',
        'application': 'Apply copper spray early morning, fertilize after treatment',
        'frequency': 'Weekly copper treatments for 3 weeks, monthly fertilizer',
        'additional_care': 'Remove affected leaves, improve air circulation, avoid wetting foliage.'
    },
    
    'Blight': {
        'fertilizer': 'Phosphorus-rich fertilizer (5-15-10) + systemic fungicide',
        'application': 'Emergency treatment with systemic fungicide, then phosphorus for root health',
        'frequency': 'Immediate fungicide treatment, weekly for 3 weeks, then monthly fertilizer',
        'additional_care': 'Improve drainage immediately, reduce watering, remove all affected plant material.'
    }
}

def get_disease_info(disease_index):
    """Get disease information by index"""
    disease_names = list(DISEASE_DATABASE.keys())
    
    if 0 <= disease_index < len(disease_names):
        disease_name = disease_names[disease_index]
        return DISEASE_DATABASE[disease_name]
    else:
        # Default to healthy if index is out of range
        return DISEASE_DATABASE['Healthy']

def get_fertilizer_recommendation(disease_name):
    """Get fertilizer recommendation for a specific disease"""
    return FERTILIZER_RECOMMENDATIONS.get(disease_name, FERTILIZER_RECOMMENDATIONS['Healthy Plant'])

def get_all_diseases():
    """Get list of all diseases in the database"""
    return list(DISEASE_DATABASE.keys())

def get_disease_by_name(disease_name):
    """Get disease information by name"""
    return DISEASE_DATABASE.get(disease_name, DISEASE_DATABASE['Healthy'])

def search_diseases_by_symptom(symptom_keyword):
    """Search diseases that match a specific symptom keyword"""
    matching_diseases = []
    
    for disease_name, disease_info in DISEASE_DATABASE.items():
        if symptom_keyword.lower() in disease_info['symptoms'].lower():
            matching_diseases.append({
                'name': disease_name,
                'info': disease_info
            })
    
    return matching_diseases

def get_prevention_tips():
    """Get general prevention tips for plant diseases"""
    return {
        'watering': 'Water at soil level to avoid wetting leaves. Ensure good drainage.',
        'air_circulation': 'Provide adequate spacing between plants for air flow.',
        'sanitation': 'Clean tools between uses and remove diseased plant material.',
        'nutrition': 'Maintain balanced nutrition with regular soil testing.',
        'monitoring': 'Inspect plants regularly for early disease detection.',
        'resistant_varieties': 'Choose disease-resistant plant varieties when possible.'
    }

def get_emergency_care_guide():
    """Get emergency care guide for severe plant diseases"""
    return {
        'immediate_isolation': 'Remove or isolate affected plants to prevent spread.',
        'remove_debris': 'Clean up all fallen leaves and diseased plant material.',
        'disinfect_tools': 'Clean all gardening tools with 10% bleach solution.',
        'adjust_watering': 'Reduce watering frequency and avoid wetting leaves.',
        'improve_drainage': 'Ensure excess water can drain away from plant roots.',
        'apply_treatment': 'Use appropriate fungicide or bactericide as recommended.'
    }

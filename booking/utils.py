import random

# List of major Indian cities for the booking system
LOCATIONS = [
    "Mumbai", "Delhi", "Bangalore", "Hyderabad", "Chennai", 
    "Kolkata", "Ahmedabad", "Pune", "Jaipur", "Lucknow", "Kochi", "Goa"
]

# Transport metadata including speeds (km/h) and base pricing logic
TRANSPORT_TYPES = {
    'plane': {
        'label': 'Flight', 
        'speed': 750, 
        'base_price': 2500, 
        'hub': "Airport", 
        'icon': 'fa-plane'
    },
    'train': {
        'label': 'Train', 
        'speed': 80, 
        'base_price': 600, 
        'hub': "Railway Station", 
        'icon': 'fa-train'
    },
    'bus': {
        'label': 'Bus', 
        'speed': 50, 
        'base_price': 400, 
        'hub': "Bus Terminus", 
        'icon': 'fa-bus'
    },
}

def format_duration(hours_float):
    """
    Converts a float value of hours into a clean 'Xh Ym' string.
    Example: 4.5 -> '4h 30m'
    """
    total_minutes = round(hours_float * 60)
    h = total_minutes // 60
    m = total_minutes % 60
    return f"{h}h {m}m" if m > 0 else f"{h}h"

def format_24h(minutes):
    """
    Converts total minutes from start of day into a 24-hour 'HH:MM' string.
    """
    h = (minutes // 60) % 24
    m = minutes % 60
    return f"{h:02d}:{m:02d}"

def generate_routes(from_city, to_city):
    """
    Business logic to generate multiple ticket options (Express, Standard, Economy)
    for each transport mode based on a mock distance calculation.
    """
    routes = []
    
    # Simple deterministic mock distance based on character differences in city names
    # ensuring the same cities always result in the same distance.
    dist = abs(len(from_city) - len(to_city)) * 200 + 400
    
    for tid, tdata in TRANSPORT_TYPES.items():
        base_dur = dist / tdata['speed']
        base_price = (dist * 4.5) + tdata['base_price']
        
        # Variations for each transport mode
        variations = [
            {'label': 'Express', 'dur_mult': 0.85, 'price_mult': 1.5, 'offset': 480},  # 08:00
            {'label': 'Standard', 'dur_mult': 1.0, 'price_mult': 1.0, 'offset': 720}, # 12:00
            {'label': 'Economy', 'dur_mult': 1.25, 'price_mult': 0.8, 'offset': 960}  # 16:00
        ]
        
        category_options = []
        for v in variations:
            dur_hrs = base_dur * v['dur_mult']
            total_min = round(dur_hrs * 60)
            
            category_options.append({
                'uid': f"{tid}-{v['label'].lower()}",
                'type': tid,
                'label': tdata['label'],
                'hub': tdata['hub'],
                'icon': tdata['icon'],
                'variant': v['label'],
                'duration_text': format_duration(dur_hrs),
                'duration_raw': dur_hrs,
                'dep_time': format_24h(v['offset']),
                'arr_time': format_24h(v['offset'] + total_min),
                'price': round(base_price * v['price_mult'])
            })
        
        # Logic to find the "Recommended" (Shortest) route within this specific category
        min_dur = min(o['duration_raw'] for o in category_options)
        for o in category_options:
            o['is_recommended'] = (o['duration_raw'] == min_dur)
            routes.append(o)
            
    # Final sort: Recommended options first, then by duration (fastest to slowest)
    return sorted(routes, key=lambda x: (not x['is_recommended'], x['duration_raw']))
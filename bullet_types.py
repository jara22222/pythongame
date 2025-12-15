# Bullet Types Configuration
# Weight affects gravity: heavier = falls faster
# Format: (name, weight_multiplier, radius, color, trail_color)

BULLET_TYPES = {
    'human': {
        'name': 'Human',
        'weight': 1.0,  # Medium weight
        'gravity_mult': 1.0,
        'radius': 7,
        'color': (255, 218, 185),  # PEACH
        'trail_color': (255, 200, 150),
    },
    'tires': {
        'name': 'Tires',
        'weight': 2.0,  # Heavy
        'gravity_mult': 2.0,
        'radius': 10,
        'color': (0, 0, 0),  # BLACK
        'trail_color': (64, 64, 64),
    },
    'basketball': {
        'name': 'Basketball',
        'weight': 0.6,  # Medium-light
        'gravity_mult': 0.6,
        'radius': 12,
        'color': (255, 140, 0),  # ORANGE
        'trail_color': (255, 165, 0),
    },
    'cannonball': {
        'name': 'Cannonball',
        'weight': 4.0,  # Extremely heavy
        'gravity_mult': 4.0,
        'radius': 9,
        'color': (64, 64, 64),  # DARK_GRAY
        'trail_color': (48, 48, 48),
    },
    'feather': {
        'name': 'Feather',
        'weight': 0.1,  # Very light
        'gravity_mult': 0.1,
        'radius': 6,
        'color': (255, 255, 255),  # WHITE
        'trail_color': (255, 240, 240),
    },
    'rock': {
        'name': 'Rock',
        'weight': 1.5,  # Medium-heavy
        'gravity_mult': 1.5,
        'radius': 8,
        'color': (139, 69, 19),  # BROWN
        'trail_color': (160, 82, 45),
    }
}

# Create a list of keys for easy iteration
BULLET_TYPE_KEYS = list(BULLET_TYPES.keys())

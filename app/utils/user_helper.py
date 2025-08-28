import random

def generate_profile_color():
    # Medium brightness range: Avoid too dark or too light
    def random_component():
        return random.randint(60, 200)

    r = random_component()
    g = random_component()
    b = random_component()
    
    return f'#{r:02X}{g:02X}{b:02X}'

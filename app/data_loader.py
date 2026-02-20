import json

def load_data():
    with open("data/venues.json") as f:
        return json.load(f)
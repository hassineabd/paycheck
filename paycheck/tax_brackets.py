"""Load IR brackets from a JSON file."""
import json
import os

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


def load(year):
    path = os.path.join(DATA_DIR, "{}_brackets.json".format(year))
    with open(path) as f:
        return json.load(f)

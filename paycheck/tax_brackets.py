"""Load IR brackets from a JSON file (cached)."""
import json
import os
from functools import lru_cache

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


@lru_cache(maxsize=None)
def load(year):
    path = os.path.join(DATA_DIR, "{}_brackets.json".format(year))
    with open(path) as f:
        return json.load(f)

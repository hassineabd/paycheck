"""Load IR brackets from a JSON file (cached, with registry)."""
import json
import os
from functools import lru_cache

DATA_DIR = os.path.join(os.path.dirname(__file__), "..", "data")


@lru_cache(maxsize=None)
def load(year):
    path = os.path.join(DATA_DIR, "{}_brackets.json".format(year))
    if not os.path.exists(path):
        raise FileNotFoundError("no brackets for year {}, see {}".format(year, DATA_DIR))
    with open(path) as f:
        return json.load(f)


def available_years():
    out = []
    for f in os.listdir(DATA_DIR):
        if f.endswith("_brackets.json"):
            try:
                out.append(int(f.split("_")[0]))
            except ValueError:
                pass
    return sorted(out)

"""Store the result into json file and load it again"""

import json
import logging
from xsmb.config import setup_logging

def save_json (result2, path: str) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(result2, f, ensure_ascii=False, indent=2)

def load_json(path: str):
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)
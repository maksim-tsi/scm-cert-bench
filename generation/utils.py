"""
Utility functions for SCM-Cert-Bench

Common utilities used across generation and evaluation:
- JSON/JSONL file I/O
- UN/LOCODE parsing and validation
- Distance calculations
- Cost computations
- Data validation helpers
"""

from typing import List, Dict, Any
import json


def load_jsonl(file_path: str) -> List[Dict[str, Any]]:
    """Load data from JSONL file."""
    data = []
    with open(file_path, 'r', encoding='utf-8') as f:
        for line in f:
            if line.strip():
                data.append(json.loads(line))
    return data


def save_jsonl(data: List[Dict[str, Any]], file_path: str) -> None:
    """Save data to JSONL file."""
    with open(file_path, 'w', encoding='utf-8') as f:
        for item in data:
            f.write(json.dumps(item, ensure_ascii=False) + '\n')


def validate_unlocode(code: str) -> bool:
    """
    Validate UN/LOCODE format.
    
    Format: 2-letter country code + 3-letter location code
    Example: PLGDN (Poland, Gdansk)
    """
    if len(code) != 5:
        return False
    return code[:2].isalpha() and code[2:].isalnum()


def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """
    Calculate great-circle distance between two points in kilometers.
    
    Uses the Haversine formula.
    """
    from math import radians, sin, cos, sqrt, atan2
    
    R = 6371  # Earth radius in kilometers
    
    lat1, lon1, lat2, lon2 = map(radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    
    a = sin(dlat/2)**2 + cos(lat1) * cos(lat2) * sin(dlon/2)**2
    c = 2 * atan2(sqrt(a), sqrt(1-a))
    
    return R * c


# TODO: Add more utility functions as needed

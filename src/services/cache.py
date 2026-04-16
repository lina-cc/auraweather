import os
import json
import hashlib
import time
from pathlib import Path
from src.core.config import CACHE_DIR, CACHE_EXPIRY_SECONDS

def _get_cache_path(key: str) -> Path:
    # Hash the key to create a safe filename
    hashed_key = hashlib.md5(key.encode('utf-8')).hexdigest()
    
    # Ensure cache directory exists
    cache_path = Path(CACHE_DIR)
    cache_path.mkdir(parents=True, exist_ok=True)
    
    return cache_path / f"{hashed_key}.json"

def get_cached_data(key: str) -> dict | None:
    path = _get_cache_path(key)
    if not path.exists():
        return None
        
    try:
        with open(path, "r", encoding="utf-8") as f:
            data = json.load(f)
            
        timestamp = data.get("_timestamp", 0)
        
        if time.time() - timestamp <= CACHE_EXPIRY_SECONDS:
            return data.get("content")
        else:
            # Expired
            return None
    except (json.JSONDecodeError, IOError, KeyError):
        return None

def set_cached_data(key: str, content: dict) -> None:
    path = _get_cache_path(key)
    try:
        data = {
            "_timestamp": time.time(),
            "content": content
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f)
    except IOError:
        pass

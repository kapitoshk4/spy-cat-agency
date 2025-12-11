import requests
from functools import lru_cache

CAT_API_URL = "https://api.thecatapi.com/v1/breeds"


@lru_cache()
def get_all_breeds() -> list[str]:
    try:
        response = requests.get(CAT_API_URL, timeout=5)
        response.raise_for_status()
        data = response.json()
        breeds = [item["name"].lower() for item in data]
        
        return breeds
    except requests.RequestException:
        return []


def validate_breed(breed: str) -> bool:
    all_breeds = get_all_breeds()

    return breed.lower() in all_breeds

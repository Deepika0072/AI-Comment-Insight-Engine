from pydantic import BaseModel
from typing import List, Dict

class SentimentResponse(BaseModel):
    results: List[Dict]
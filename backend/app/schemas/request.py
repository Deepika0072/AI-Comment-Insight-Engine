from pydantic import BaseModel
from typing import List

class CommentRequest(BaseModel):
    comments: List[str]
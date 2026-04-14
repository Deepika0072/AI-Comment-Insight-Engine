from fastapi import APIRouter
from app.schemas.request import CommentRequest
from app.schemas.response import SentimentResponse
from app.services.sentiment_service import analyze_comments

router = APIRouter()

@router.post("/analyze", response_model=SentimentResponse)
def analyze_comments_api(request: CommentRequest):
    return {"results": analyze_comments(request.comments)}
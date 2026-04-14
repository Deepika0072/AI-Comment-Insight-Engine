from fastapi import APIRouter
from app.services.youtube_service import get_youtube_comments

router = APIRouter()

@router.get("/youtube-comments")
def fetch_comments(url: str):
    comments = get_youtube_comments(url)
    return {"comments": comments}
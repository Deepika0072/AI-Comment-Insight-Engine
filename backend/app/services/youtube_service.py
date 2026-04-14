from googleapiclient.discovery import build
from app.config.settings import settings

def extract_video_id(url: str):
    if "v=" in url:
        return url.split("v=")[-1].split("&")[0]
    return url

def get_youtube_comments(video_url: str, max_comments=50):
    api_key = settings.YOUTUBE_API_KEY
    youtube = build("youtube", "v3", developerKey=api_key)

    video_id = extract_video_id(video_url)

    comments = []

    request = youtube.commentThreads().list(
        part="snippet",
        videoId=video_id,
        maxResults=100
    )

    response = request.execute()

    while request and len(comments) < max_comments:
        for item in response["items"]:
            comment = item["snippet"]["topLevelComment"]["snippet"]["textDisplay"]
            comments.append(comment)

        if "nextPageToken" in response:
            request = youtube.commentThreads().list(
                part="snippet",
                videoId=video_id,
                maxResults=100,
                pageToken=response["nextPageToken"]
            )
            response = request.execute()
        else:
            break

    return comments[:max_comments]
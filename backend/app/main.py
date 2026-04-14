from fastapi import FastAPI
from app.routes import sentiment
from app.routes import sentiment, youtube
app = FastAPI(title="AI Comment Analyzer API")

app.include_router(sentiment.router)
app.include_router(youtube.router)

@app.get("/")
def root():
    return {"message": "API is running successfully!"}
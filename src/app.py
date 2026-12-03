from fastapi import FastAPI, HTTPException
from src.schemas import PostCreate, PostRespose
from src.db import Post, create_db_and_tables, create_async_engine
from sqlalchemy.ext.asyncio import AsyncSession 
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await create_db_and_tables()
    yield

app = FastAPI(lifespan=lifespan)

text_posts = {
    1: {
        "title": "Getting Started with React",
        "content": "Learn the fundamentals of components, props, and state management to build modern web interfaces."
    },
    2: {
        "title": "Top 5 Street Foods in Mumbai",
        "content": "From spicy Vada Pav to tangy Sev Puri, explore the iconic flavours that define Mumbai's street food scene."
    },
    3: {
        "title": "Quarterly Project Update",
        "content": "The backend migration is complete, and API response times have improved by 35% across all endpoints."
    },
    4: {
        "title": "Monsoon Travel Checklist",
        "content": "Pack waterproof footwear, a sturdy umbrella, quick-dry clothing, and zip-lock pouches for electronics."
    },
    5: {
        "title": "Understanding UPI Autopay",
        "content": "Set up recurring mandates for utility bills, OTT subscriptions, and SIP investments seamlessly."
    }
}

@app.get('/hello-world')
def  hello_world():
    return { "message": "Hello World!" }


@app.get("/posts")
def get_all_posts(limit: int = None) -> list[PostRespose]:
    if limit:
        return list(text_posts.values())[:limit]
    return list(text_posts.values())


@app.get("/posts/{id}")
def get_post_by_id(id: str) -> PostRespose:
    if id not in text_posts:
        raise HTTPException(status_code=404, detail="Post not found!")

    return text_posts.get(id)


@app.post("/posts")
def create_post(post: PostCreate) -> PostRespose:
    new_post= { "title": post.title, "content": post.content }
    text_posts[max(text_posts.keys()) + 1] = new_post
    return new_post



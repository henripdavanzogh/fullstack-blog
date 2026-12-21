from datetime import datetime

from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates

app = FastAPI()
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")
LIMIT = 10


authors = {
    1: {
        "id": 1,
        "username": "CoreySchafer",
        "image_path": "/static/profile_pics/default.jpg",
    },
    2: {
        "id": 2,
        "username": "JaneDoe",
        "image_path": "/static/profile_pics/default.jpg",
    },
    3: {
        "id": 3,
        "username": "JohnSmith",
        "image_path": "/static/profile_pics/default.jpg",
    },
}
posts: list[dict] = [
    {
        "id": 1,
        "author": authors[1],
        "title": "FastAPI is Awesome",
        "content": "This framework is really easy to use and super fast.",
        "date_posted": datetime(2025, 4, 20),
    },
    {
        "id": 2,
        "author": authors[2],
        "title": "Python is Great for Web Development",
        "content": "Python is a great language for web development, and FastAPI makes it even better.",
        "date_posted": datetime(2025, 4, 21),
    },
    {
        "id": 3,
        "author": authors[3],
        "title": "Learning Backend Development",
        "content": "Building REST APIs with Python is a great way to improve backend development skills.",
        "date_posted": datetime(2025, 4, 22),
    },
]


@app.get("/", include_in_schema=False)
@app.get("/posts", include_in_schema=False)
def home(request: Request):
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "posts": posts[:LIMIT],
            "title": "Home",
            "limit": LIMIT,
            "has_more": len(posts) > LIMIT,
        },
    )


@app.get("/posts/{post_id}", include_in_schema=False)
def post_page(request: Request, post_id: int):
    post = next((p for p in posts if p["id"] == post_id), None)
    if post is None:
        raise HTTPException(status_code=404, detail="Post not found")
    # provisório: reaproveita o home.html até você criar um post.html
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "posts": [post],
            "title": post["title"],
            "limit": LIMIT,
            "has_more": False,
        },
    )


@app.get("/users/{user_id}/posts", include_in_schema=False)
def user_posts(request: Request, user_id: int):
    user_list = [p for p in posts if p["author"]["id"] == user_id]
    return templates.TemplateResponse(
        request,
        "home.html",
        {
            "posts": user_list,
            "title": "Posts",
            "limit": LIMIT,
            "has_more": False,
        },
    )


# Páginas provisórias, até você criar os templates de verdade
@app.get("/login", include_in_schema=False)
def login_page():
    return HTMLResponse("Login (em construção)")


@app.get("/register", include_in_schema=False)
def register_page():
    return HTMLResponse("Register (em construção)")


@app.get("/account", include_in_schema=False)
def account_page():
    return HTMLResponse("Account (em construção)")


@app.get("/api/posts")
def get_posts(skip: int = 0, limit: int = LIMIT):
    page = posts[skip : skip + limit]
    return {"posts": page, "has_more": skip + limit < len(posts)}

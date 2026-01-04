from fastapi import FastAPI, HTTPException
from app.schemas import Post
app = FastAPI()

text_posts = {1: {"title": "First post", "content": "Second post"}, 
              2: {"title": "Second post", "content": "This is the content of the second post"},
              3: {"title": "Third post", "content": "This is the content of the third post"},
              4: {"title": "Fourth post", "content": "This is the content of the fourth post"},
              5: {"title": "Fifth post", "content": "This is the content of the fifth post"}}
@app.get("/posts")
def get_all_posts(limit: int = None, skip: int = 0):
    if limit is not None:
        return {k: text_posts[k] for k in list(text_posts.keys())[skip: skip + limit]}
    return text_posts

@app.get("/posts/{post_id}")
def get_post(post_id: str):
    post = text_posts.get(int(post_id))
    if post:
        return {"title": post["title"], "content": post["content"]}
    return HTTPException(status_code=404, detail="Post not found")

@app.post("/posts")
def create_post(pst: Post):
    if pst.title in [post["title"] for post in text_posts.values()]:
        return HTTPException(status_code=400, detail="Post ID already exists")
    text_posts[max(text_posts.keys()) + 1] = {"title": pst.title, "content": pst.content}
    return text_posts
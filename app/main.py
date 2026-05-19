import os
from fastapi import FastAPI
from pymongo import MongoClient
from bson import ObjectId

app = FastAPI()
MONGO_URI = os.getenv(
    "MONGO_URI",
    "mongodb://mongodb-0.mongodb-headless.posts-app.svc.cluster.local:27017,"
    "mongodb-1.mongodb-headless.posts-app.svc.cluster.local:27017,"
    "mongodb-2.mongodb-headless.posts-app.svc.cluster.local:27017/"
    "?replicaSet=rs0"
)
client= MongoClient(MONGO_URI)
db = client.blog
posts=db.posts

def serialize(post):
    return {
        "id": str(post["_id"]),
        "title": post["title"],
        "content": post["content"]
    }


@app.get("/")
def root():
    try:
        client.admin.command('ping')
        return {"status": "Connected successfully to MongoDB!", "api": "FastAPI is running"}
    except Exception as e:
        return {"status": "Failed to connect", "error": str(e)}
    
@app.post("/posts")
def create_post(post: dict):
    result = posts.insert_one(post)
    created = posts.find_one({"_id": result.inserted_id})
    return serialize(created)


@app.get("/posts")
def get_posts():
    return [serialize(p) for p in posts.find()]


@app.get("/posts/{post_id}")
def get_post(post_id: str):
    post = posts.find_one({"_id": ObjectId(post_id)})
    return serialize(post)


@app.put("/posts/{post_id}")
def update_post(post_id: str, data: dict):
    posts.update_one({"_id": ObjectId(post_id)}, {"$set": data})
    updated = posts.find_one({"_id": ObjectId(post_id)})
    return serialize(updated)


@app.delete("/posts/{post_id}")
def delete_post(post_id: str):
    posts.delete_one({"_id": ObjectId(post_id)})
    return {"message": "Post deleted successfully"}
    

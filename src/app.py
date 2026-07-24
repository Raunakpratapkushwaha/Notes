from fastapi import FastAPI , HTTPException

app = FastAPI () 

test_post = {
        1: {"title" : "Post 1", "Content" : "This post is Post 1"}, 
        2: {"title" : "Post 2", "Content" : "This post is Post 2"},
        3: {"title" : "Post 3", "Content" : "This post is Post 3"},
        4: {"title" : "Post 4", "Content" : "This post is Post 4"}, 
        5: {"title" : "Post 5", "Content" : "This post is Post 5"},
        6: {"title" : "Post 6", "Content" : "This post is Post 6"},
        7: {"title" : "Post 7", "Content" : "This post is Post 7"}, 
        8: {"title" : "Post 8", "Content" : "This post is Post 8"},
        9: {"title" : "Post 9", "Content" : "This post is Post 9"},
    }

@app.get("/") 
def home() :
    return "Nothing in here Yet" 

@app.get("/posts") 
def get_all_posts() :
    return test_post

@app.get("/posts/{id}")
def get_post(id : int) :
    if id not in test_post:
        raise HTTPException(status_code=404 , detail = "Post Not Found !")
    
    return test_post.get(id) 
from fastapi import FastAPI

app = FastAPI(title="AI Brick Buddy API")

@app.get("/hello")
def hello():
    return {"message": "Hello from AI Brick Buddy!"}
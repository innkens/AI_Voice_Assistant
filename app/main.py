from fastapi import FastAPI

app = FastAPI(title="AI Voice Assistant")


@app.get("/")
def home():
    return {"message": "AI Voice Assistant is running"}
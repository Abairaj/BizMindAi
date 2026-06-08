from fastapi import FastAPI

app = FastAPI(
    title="BizMind AI API"
)


@app.get("/")
def root():
    return {
        "message": "BizMind AI Backend Running"
    }
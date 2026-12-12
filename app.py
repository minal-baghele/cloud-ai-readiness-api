from fastapi import FastAPI

app = FastAPI(title="Cloud AI Readiness API")

@app.get("/")
def home():
    return {"status": "Live on Cloud!", "message": "Welcome to my Cloud + AI API"}

@app.get("/check-readiness")
def check_readiness(python_score: int, sql_score: int):
    avg = (python_score + sql_score) / 2
    level = "Job Ready" if avg >= 70 else "Needs Practice"
    return {
        "average_score": avg,
        "readiness_level": level
    }
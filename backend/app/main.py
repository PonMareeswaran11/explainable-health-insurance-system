from fastapi import FastAPI

app = FastAPI(title="Explainable Health Insurance System")

@app.get("/")
def root():
    return {"status": "Backend is running"}

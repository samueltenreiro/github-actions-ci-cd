from fastapi import FastAPI

app = FastAPI(title="CI/CD Demo API", version="1.0.0")

@app.get("/")
def root():
    return {"message": "Hello from CI/CD pipeline", "status": "ok"}

@app.get("/health")
def health():
    return {"status": "healthy"}

@app.get("/version")
def version():
    return {"version": "1.0.0"}

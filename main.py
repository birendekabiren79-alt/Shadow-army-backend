from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="Shadow Army API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def home():
    return {
        "project": "Shadow Army",
        "status": "Online",
        "phase": 3
    }

@app.get("/health")
def health():
    return {"status": "healthy"}

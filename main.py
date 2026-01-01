import os
from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from fastapi.middleware.cors import CORSMiddleware
from api import content, run, reflect

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

# Absolute path to UI folder inside backend
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
UI_DIR = os.path.join(BASE_DIR, "ui")  # <-- ui inside backend

if not os.path.exists(UI_DIR):
    raise RuntimeError(f"UI directory does not exist at {UI_DIR}")

# Mount static files
app.mount("/static", StaticFiles(directory=UI_DIR), name="static")

# Serve index.html at root
@app.get("/")
def root():
    index_file = os.path.join(UI_DIR, "index.html")
    if not os.path.exists(index_file):
        raise RuntimeError(f"index.html does not exist at {index_file}")
    return FileResponse(index_file)

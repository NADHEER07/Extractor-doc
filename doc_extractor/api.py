from fastapi import FastAPI, UploadFile, File
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
import shutil
import os
from extractor import extract_patta  # We'll wrap your logic in a function

app = FastAPI()

# Allow frontend (React/Vite) to talk with backend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Or ["http://localhost:5173"] if you want strict
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

UPLOAD_DIR = "uploads"
os.makedirs(UPLOAD_DIR, exist_ok=True)

@app.post("/upload-patta/")
async def upload_patta(file: UploadFile = File(...)):
    file_path = os.path.join(UPLOAD_DIR, file.filename)
    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Run your extractor logic
    patta_info, map_file = extract_patta(file_path)

    return {
        "status": "success",
        "data": patta_info,
        "map_url": f"http://localhost:8000/{map_file}"
    }

# Static files (map.html)
from fastapi.staticfiles import StaticFiles
app.mount("/", StaticFiles(directory="doc_extractor", html=True), name="static")

if __name__ == "__main__":
    uvicorn.run("api:app", host="0.0.0.0", port=8000, reload=True)

import os
from uuid import uuid4
from fastapi import FastAPI, File, UploadFile, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi.staticfiles import StaticFiles
import numpy as np
import cv2
import json

app = FastAPI()

app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")

if not os.path.exists("static/uploads"):
    os.makedirs("static/uploads")

@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse("home.html", {"request": request})

@app.post("/upload/", response_class=HTMLResponse)
async def upload_image(request: Request, file: UploadFile = File(...)):
    image_data = await file.read()
    file_extension = file.filename.split(".")[-1]
    filename = f"{uuid4()}.{file_extension}"
    file_path = os.path.join("static", "uploads", filename)

    with open(file_path, "wb") as f:
        f.write(image_data)

    np_array = np.frombuffer(image_data, np.uint8)
    img = cv2.imdecode(np_array, cv2.IMREAD_COLOR)
    
    # Get image dimensions
    height, width = img.shape[:2]
    
    # Split channels (OpenCV uses BGR, so we reverse to RGB)
    b, g, r = cv2.split(img)

    # Convert to lists for JSON serialization
    rgb_array = {"R": r.tolist(), "G": g.tolist(), "B": b.tolist()}
    
    # Calculate statistics for each channel
    stats = {
        "R": {
            "min": int(np.min(r)),
            "max": int(np.max(r)),
            "mean": float(np.mean(r)),
            "std": float(np.std(r))
        },
        "G": {
            "min": int(np.min(g)),
            "max": int(np.max(g)),
            "mean": float(np.mean(g)),
            "std": float(np.std(g))
        },
        "B": {
            "min": int(np.min(b)),
            "max": int(np.max(b)),
            "mean": float(np.mean(b)),
            "std": float(np.std(b))
        }
    }
    
    # Create histograms for each channel
    hist_r = cv2.calcHist([r], [0], None, [256], [0, 256])
    hist_g = cv2.calcHist([g], [0], None, [256], [0, 256])
    hist_b = cv2.calcHist([b], [0], None, [256], [0, 256])
    
    histograms = {
        "R": hist_r.flatten().tolist(),
        "G": hist_g.flatten().tolist(),
        "B": hist_b.flatten().tolist()
    }

    return templates.TemplateResponse("display.html", {
        "request": request,
        "image_path": f"/static/uploads/{filename}",
        "rgb_array": rgb_array,
        "image_info": {
            "width": width,
            "height": height,
            "total_pixels": width * height,
            "filename": file.filename
        },
        "stats": stats,
        "histograms": histograms
    })

from fastapi import FastAPI, BackgroundTasks, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
from typing import Optional
import os
import asyncio

from core.generator import get_available_themes, get_coordinates, create_poster, generate_output_filename, POSTERS_DIR

app = FastAPI(title="MapToCanvas API")

# Ensure posters directory exists
os.makedirs(POSTERS_DIR, exist_ok=True)

class GenerateRequest(BaseModel):
    city: str
    country: str
    theme: str = "terracotta"
    width: float = 12.0
    height: float = 16.0
    dist: int = 18000

@app.get("/api/themes")
def list_themes():
    return {"themes": get_available_themes()}

@app.post("/api/generate")
def generate_poster(req: GenerateRequest, background_tasks: BackgroundTasks):
    try:
        point = get_coordinates(req.city, req.country)
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))
        
    output_file = generate_output_filename(req.city, req.theme, "png")
    
    # Run the generator synchronously for simplicity
    try:
        create_poster(
            city=req.city,
            country=req.country,
            point=point,
            dist=req.dist,
            output_file=output_file,
            output_format="png",
            theme_name=req.theme,
            width=req.width,
            height=req.height
        )
    except Exception as e:
        print(f"Error generating poster: {e}")
        raise HTTPException(status_code=500, detail=f"Poster generation failed: {str(e)}")
    
    filename = os.path.basename(output_file)
    return {"status": "success", "file_url": f"/posters/{filename}"}

@app.get("/posters/{filename}")
def get_poster(filename: str):
    file_path = os.path.join(POSTERS_DIR, filename)
    if not os.path.exists(file_path):
        raise HTTPException(status_code=404, detail="Poster not found")
    return FileResponse(file_path)

# Serve the web frontend statically
app.mount("/", StaticFiles(directory="web", html=True), name="web")

from fastapi import FastAPI ,File , Form , UploadFile
from fast_api.image_conversion import convert_to_image
from src.pipeline import Pipeline
import uvicorn
import requests

app =FastAPI()
pipeline = Pipeline()

@app.post("/get_score")
async def get_score(job_desc : str = Form(...) , pdf : UploadFile = File(...)) :
  bytes_pdf = await pdf.read()
  images = convert_to_image(bytes_pdf)[:3]
  response = pipeline.answer(job_desc , images)
  return {"answer" : response}



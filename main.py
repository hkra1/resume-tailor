from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI(title="Resume Tailor")

@app.post("/tailor")
async def tailor_resume(profile: dict, job: dict):
    # TODO: Jinja templating + docx generation
    return {"status": "success", "download_url": "tailored_resume.docx"}

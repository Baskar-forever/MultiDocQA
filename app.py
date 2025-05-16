# main.py
import os
import uuid
from fastapi import FastAPI, UploadFile, File, Form
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from tempfile import NamedTemporaryFile

from dotenv import load_dotenv
from base_app import DocQA

load_dotenv()

app = FastAPI()

# Allow access from any frontend (adjust for production)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/ask")
async def ask_question(file: UploadFile = File(...), question: str = Form(...)):
    try:
        # Save uploaded file temporarily
        suffix = "." + file.filename.split(".")[-1]
        with NamedTemporaryFile(delete=False, suffix=suffix) as tmp:
            tmp.write(await file.read())
            tmp_path = tmp.name

        # Run DocQA
        qa = DocQA(tmp_path)
        answer = qa.response(question)

        # Clean up
        os.remove(tmp_path)
        return JSONResponse({"answer": answer})

    except ValueError as ve:
        return JSONResponse(status_code=400, content={"error": str(ve)})
    except Exception as e:
        return JSONResponse(status_code=500, content={"error": str(e)})

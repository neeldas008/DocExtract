from fastapi import FastAPI, UploadFile, File, Form
from parser import parse_pdf
from analyzer import generate_test_cases
from normalize import normalize_text
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI(title="DocExtract API")

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],  # Vite default port
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.get("/")
def read_root():
    return {"message": "Welcome to DocExtract API"}

@app.get("/health")
def health_check():
    return {"status": "healthy"}

@app.post("/upload")
async def upload_file(
    file: UploadFile = File(...),
    system_prompt: str = Form(None)
):
    content = await file.read()
    extracted_text = ""
    
    if file.content_type == "application/pdf" or file.filename.lower().endswith(".pdf"):
        extracted_text = parse_pdf(content)
    else:
        # Fallback/Mock for other types
        return {
            "filename": file.filename,
            "content_type": file.content_type,
            "status": "error",
            "message": "Only PDF files are supported for parsing at the moment.",
            "extracted_data": {}
        }
    
    clean_text = normalize_text(extracted_text)
    test_cases = generate_test_cases(clean_text, system_prompt)

    
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "status": "success",
        "extracted_data": {
            "text": extracted_text,
            "summary": extracted_text[:200] + "..." if extracted_text else "No text extracted.",
            "test_cases": test_cases
        }
    }

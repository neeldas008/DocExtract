from fastapi import FastAPI, UploadFile, File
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
async def upload_file(file: UploadFile = File(...)):
    # Simulate extraction
    return {
        "filename": file.filename,
        "content_type": file.content_type,
        "status": "success",
        "extracted_data": {
            "title": "Mock Document Title",
            "date": "2023-10-27",
            "summary": "This is a mock summary of the uploaded document content."
        }
    }

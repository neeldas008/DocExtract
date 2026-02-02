from pypdf import PdfReader
from io import BytesIO

def parse_pdf(file_content: bytes) -> str:
    """
    Extracts text from a PDF file content.
    
    Args:
        file_content: The bytes content of the PDF file.
        
    Returns:
        The extracted text as a string.
    """
    try:
        reader = PdfReader(BytesIO(file_content))
        text = ""
        for page in reader.pages:
            text += page.extract_text() + "\n"
        return text.strip()
    except Exception as e:
        print(f"Error parsing PDF: {e}")
        return ""

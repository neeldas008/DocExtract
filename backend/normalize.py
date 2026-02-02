import re

def normalize_text(text: str) -> str:
    text = text.replace("\r", "\n")
    text = re.sub(r'\n{2,}', '\n\n', text)   # normalize spacing
    text = re.sub(r'[ \t]+', ' ', text)     # remove extra spaces
    return text.strip()
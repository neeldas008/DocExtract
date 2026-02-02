import re

def extract_metadata(req_text: str) -> dict:
    def find(label):
        pattern = rf"{label}:\s*(.+)"
        match = re.search(pattern, req_text, re.IGNORECASE)
        return match.group(1).strip() if match else None

    return {
        "user": find("User"),
        "screen": find("Screen Name"),
        "logic": find("Logic"),
        "details": find("Details"),
        "validation": find("Validation")
    }
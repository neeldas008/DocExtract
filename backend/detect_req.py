import re

REQ_PATTERN = r"(BR-\d+\.\d+)"

def split_by_requirements(text: str):
    matches = list(re.finditer(REQ_PATTERN, text))
    requirements = []

    for i, match in enumerate(matches):
        start = match.start()
        end = matches[i + 1].start() if i + 1 < len(matches) else len(text)

        req_id = match.group(1)
        req_text = text[start:end].strip()

        requirements.append({
            "requirement_id": req_id,
            "raw_text": req_text
        })

    return requirements

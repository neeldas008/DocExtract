import json
from llm import call_llm
from detect_req import split_by_requirements
from semantic import extract_metadata
from llm_ready import build_llm_payload

def generate_test_cases(text: str, system_prompt: str = None) -> list:
    """
    Generates structured test cases from the provided text using a preprocessing pipeline and Gemini LLM.
    """
    if not text:
        return []

    # 1. Split text into requirement blocks (e.g., using BR-x.x patterns)
    req_blocks = split_by_requirements(text)
    
    if not req_blocks:
        # Fallback to direct analysis if no patterns found
        effective_prompt = system_prompt or "Identify requirements and generate test cases. Return as a JSON array."
        return call_llm(effective_prompt, text)

    # 2. Extract metadata and build structured payloads for each block
    llm_inputs = []
    for req in req_blocks:
        req["metadata"] = extract_metadata(req["raw_text"])
        # You might want to define the 'type' here or in detect_req.py
        req["type"] = "Functional" 
        llm_inputs.append(build_llm_payload(req))

    # 3. Call LLM with the structured data
    effective_prompt = system_prompt or "You are a QA expert. Analyze the following structured requirements and generate test cases."
    
    print(f"Calling LLM with {len(llm_inputs)} structured requirement blocks...")
    
    # We send the entire structured list for a single, high-context LLM call
    test_cases = call_llm(effective_prompt, json.dumps(llm_inputs, indent=2))
    return test_cases

def build_llm_payload(req):
    return {
        "requirement_id": req.get("requirement_id", "Unknown"),
        "requirement_type": req.get("type", "Functional"),
        "context": {
            "user": req.get("metadata", {}).get("user", "System"),
            "screen": req.get("metadata", {}).get("screen", "General")
        },
        "requirement_text": req.get("raw_text", ""),
        "instructions": (
            "Identify business intent, success scenarios, "
            "failure scenarios, boundary cases, and negative cases."
        )
    }
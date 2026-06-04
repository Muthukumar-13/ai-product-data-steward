import os
import json
from fastapi import FastAPI
from google import genai
from google.genai import types

app = FastAPI()

# 1. Initialize the official Gemini Client
API_KEY = os.environ.get("GEMINI_API_KEY")
client = genai.Client(api_key=API_KEY)

# 2. Define our target data schema
EXPECTED_SCHEMA = """
{
    "brand": "string or unknown",
    "product_name": "string",
    "attributes": {
        "color": "string or null",
        "size_or_storage": "string or null"
    }
}
"""

def clean_text_with_ai(raw_text: str) -> dict:
    """Sends text to Gemini using the native library with forced JSON output."""
    
    system_prompt = (
        f"You are an enterprise Master Data Steward. Clean the input text and map it "
        f"strictly to this JSON schema layout: {EXPECTED_SCHEMA}. Fix obvious typos."
    )

    # The official library lets us strictly demand JSON
    response = client.models.generate_content(
        model='gemini-2.5-flash', 
        contents=f"Raw Text: {raw_text}",
        config=types.GenerateContentConfig(
            system_instruction=system_prompt,
            temperature=0.0,
            response_mime_type="application/json"
        ),
    )
    
    return json.loads(response.text)

# 3. The API Endpoint
@app.post("/process-steward/")
def steward_pipeline(raw_input: str):
    structured_data = clean_text_with_ai(raw_input)
    
    # MDM Quality Gate Validation
    validation_status = "PASSED"
    flags = []
    
    if structured_data.get("brand") == "unknown":
        validation_status = "FLAGGED"
        flags.append("Missing mandatory master attribute: Brand")
        
    return {
        "original_input": raw_input,
        "clean_data": structured_data,
        "quality_gate_status": validation_status,
        "flags": flags
    }
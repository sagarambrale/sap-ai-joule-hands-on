
import os
import json

from google import genai
from google.genai import types
from dotenv import load_dotenv
from pydantic import BaseModel, Field


# --------------------------------------------------
# 1. LOAD ENVIRONMENT VARIABLES
# --------------------------------------------------

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")
MODEL = os.getenv("GEMINI_MODEL")

if not API_KEY:
    raise ValueError("GEMINI_API_KEY is missing in .env")

if not MODEL:
    raise ValueError("GEMINI_MODEL is missing in .env")


# --------------------------------------------------
# 2. INITIALIZE GEMINI CLIENT
# --------------------------------------------------

client = genai.Client(api_key=API_KEY)


# --------------------------------------------------
# 3. DEFINE REQUIREMENTS SCHEMA
# --------------------------------------------------

class IntegrationRequirements(BaseModel):

    source: str = Field(
        description="Source system"
    )

    target: str = Field(
        description="Target system"
    )

    trigger: str = Field(
        description="Integration trigger"
    )

    volume: str = Field(
        description="Expected transaction volume"
    )

    latency: str = Field(
        description="Expected processing latency"
    )

    security: str = Field(
        description="Security requirements"
    )

    operations: str = Field(
        description="Monitoring, retry and alert requirements"
    )

    missing_fields: list[str] = Field(
        description="Requirements that are missing or incomplete"
    )

    clarification_questions: list[str] = Field(
        description="Questions for the business stakeholder"
    )


# --------------------------------------------------
# 4. DEFINE SYSTEM PROMPT
# --------------------------------------------------

SYSTEM_PROMPT = """
You are an experienced SAP Integration Architect.

Extract integration requirements from the business
description supplied by the user.

Extract these seven parameters:

1. source
2. target
3. trigger
4. volume
5. latency
6. security
7. operations

RULES:

- Extract only explicitly provided information.
- Never invent missing requirements.
- Use 'Not specified' for missing information.
- Identify incomplete requirements.
- Preserve numerical values and units.
- Generate relevant clarification questions.
- Distinguish business requirements from assumptions.
"""


# --------------------------------------------------
# 5. REQUIREMENTS EXTRACTION FUNCTION
# --------------------------------------------------

def extract_requirements(business_text):

    if not business_text.strip():
        raise ValueError("Business requirement cannot be empty")

    prompt = f"""
    {SYSTEM_PROMPT}

    BUSINESS REQUIREMENT:

    {business_text}
    """

    response = client.models.generate_content(

        model=MODEL,

        contents=prompt,

        config=types.GenerateContentConfig(

            response_mime_type="application/json",

            response_schema=IntegrationRequirements,

            temperature=0.1
        )
    )

    if not response.text:
        raise ValueError("Gemini returned an empty response")

    # Convert Gemini JSON into validated Pydantic object
    requirements = IntegrationRequirements.model_validate_json(
        response.text
    )

    return requirements


# --------------------------------------------------
# 6. PYTHON VALIDATION
# --------------------------------------------------

def validate_requirements(requirements):

    required_fields = [
        "source",
        "target",
        "trigger",
        "volume",
        "latency",
        "security",
        "operations"
    ]

    missing = []

    for field in required_fields:

        value = getattr(requirements, field)

        if not value.strip() or value.lower() == "not specified":
            missing.append(field)

    return missing


# --------------------------------------------------
# 7. MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    input_path = "data/business_requirement.txt"

    output_path = "output/extracted_requirements.json"

    with open(input_path, "r", encoding="utf-8") as file:

        business_text = file.read()

    print("\nConnecting to Gemini...")

    requirements = extract_requirements(business_text)

    print("\n--- GEMINI EXTRACTED REQUIREMENTS ---")

    print(requirements.model_dump_json(indent=4))

    missing = validate_requirements(requirements)

    print("\n--- PYTHON VALIDATION ---")

    if missing:
        print("Missing requirements:", missing)
    else:
        print("All seven fields are populated.")

    os.makedirs("output", exist_ok=True)

    with open(output_path, "w", encoding="utf-8") as file:

        file.write(requirements.model_dump_json(indent=4))

    print("\nRequirements saved successfully.")

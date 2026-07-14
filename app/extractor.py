import json
import os

from dotenv import load_dotenv
from google import genai

load_dotenv()

client = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))


def extract_claim_data(document_text):

    try:

        prompt = f"""
You are an insurance claims assistant.

Extract the following information.

Return ONLY valid JSON.

{{
  "policyNumber": "",
  "policyholderName": "",
  "effectiveDates": "",
  "incidentDate": "",
  "incidentTime": "",
  "location": "",
  "description": "",
  "claimant": "",
  "thirdParties": "",
  "contactDetails": "",
  "assetType": "",
  "assetId": "",
  "estimatedDamage": "",
  "claimType": "",
  "attachments": "",
  "initialEstimate": ""
}}

FNOL Document:

{document_text}
"""

        response = client.models.generate_content(
            model="models/gemini-flash-latest",
            contents=prompt
        )

        text = response.text.replace("```json", "").replace("```", "").strip()

        return json.loads(text)

    except Exception as e:
        print("Extraction Error:", e)
        return {}
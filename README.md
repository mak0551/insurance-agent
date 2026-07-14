# Autonomous Insurance Claims Processing Agent

## Overview

This project is a Python-based AI-powered insurance claims processing agent that extracts information from FNOL (First Notice of Loss) documents, validates mandatory fields, classifies claims, and recommends the appropriate processing workflow.

The solution uses Google's Gemini model for intelligent information extraction and Python-based business rules for validation and routing.

---

## Features

- Extracts key claim information from PDF and TXT FNOL documents
- Identifies missing mandatory fields
- Classifies claims into the appropriate workflow
- Provides reasoning for each routing decision
- Generates structured JSON output

---

## Technologies Used

- Python 3
- Google Gemini API
- pdfplumber
- python-dotenv
- Pydantic

---

## Project Structure

```
insurance-agent/

├── app/
│   ├── main.py
│   ├── parser.py
│   ├── extractor.py
│   ├── validator.py
│   ├── router.py
│
├── sample_docs/
│   ├── fnol1.txt
│   ├── fnol2.txt
│   ├── fnol3.txt
│   └── ACORD-Automobile-Loss-Notice-12.05.16.pdf
│
├── output/
│
├── requirements.txt
├── README.md
├── .env.example
└── .gitignore
```

---

## Routing Rules

| Condition | Route |
|-----------|-------|
| Estimated Damage < ₹25,000 | Fast-track |
| Missing mandatory fields | Manual Review |
| Description contains fraud, inconsistent, staged | Investigation Flag |
| Claim Type = Injury | Specialist Queue |
| Otherwise | Standard Processing |

---

## Installation

Clone the repository

```bash
git clone <repository-url>
```

Create a virtual environment

```bash
python -m venv venv
```

Activate the environment

Windows

```bash
venv\Scripts\activate
```

Install dependencies

```bash
pip install -r requirements.txt
```

---

## Configuration

Create a `.env` file in the project root.

```
GEMINI_API_KEY=your_api_key_here
```

---

## Running the Project

Example:

```bash
python app/main.py sample_docs/fnol1.txt
```

The generated JSON output will be saved in the `output` folder.

---

## Sample Output

```json
{
  "extractedFields": {
    "policyNumber": "POL123456",
    "policyholderName": "John Doe"
  },
  "missingFields": [],
  "recommendedRoute": "Fast-track",
  "reasoning": "Estimated damage is below ₹25,000."
}
```

---

## Notes

The provided ACORD PDF is a blank FNOL template and does not contain populated claim data. To demonstrate the extraction and routing workflow, three sample FNOL text documents have been included. The application supports both PDF and TXT document formats.

---

## Future Improvements

- OCR support for scanned PDFs
- REST API using FastAPI
- Confidence score for extracted fields
- Batch processing of multiple FNOL documents
- Logging and monitoring

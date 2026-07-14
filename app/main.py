import sys
import json
import os

from parser import read_document
from extractor import extract_claim_data
from validator import validate_claim
from router import route_claim


def main():

    if len(sys.argv) != 2:
        print("Usage:")
        print("python main.py <file_path>")
        return

    file_path = sys.argv[1]

    document_text = read_document(file_path)

    # print(document_text)

    extracted_fields = extract_claim_data(document_text)

    missing_fields = validate_claim(extracted_fields)

    route, reason = route_claim(
        extracted_fields,
        missing_fields
    )

    result = {
        "extractedFields": extracted_fields,
        "missingFields": missing_fields,
        "recommendedRoute": route,
        "reasoning": reason
    }

    os.makedirs("../output", exist_ok=True)

    file_name = os.path.splitext(os.path.basename(file_path))[0]

    # output_file = "../output/result.json"
    output_file = f"../output/{file_name}.json"

    with open(output_file, "w") as file:
        json.dump(result, file, indent=4)

    print(json.dumps(result, indent=4))


if __name__ == "__main__":
    main()
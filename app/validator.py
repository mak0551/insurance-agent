REQUIRED_FIELDS = [
    "policyNumber",
    "policyholderName",
    "effectiveDates",
    "incidentDate",
    "incidentTime",
    "location",
    "description",
    "claimant",
    "contactDetails",
    "assetType",
    "assetId",
    "estimatedDamage",
    "claimType",
    "attachments",
    "initialEstimate"
]


def validate_claim(claim_data):

    missing_fields = []

    for field in REQUIRED_FIELDS:

        value = claim_data.get(field)

        if value is None:
            missing_fields.append(field)

        elif isinstance(value, str) and value.strip() == "":
            missing_fields.append(field)

    return missing_fields
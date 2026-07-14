def route_claim(claim_data, missing_fields):

    description = str(claim_data.get("description", "")).lower()
    claim_type = str(claim_data.get("claimType", "")).lower()

    estimated_damage = claim_data.get("estimatedDamage", 0)

    try:
        estimated_damage = float(
            str(estimated_damage).replace(",", "").replace("₹", "")
        )
    except:
        estimated_damage = 0

    # Rule 1
    if any(word in description for word in ["fraud", "staged", "inconsistent"]):
        return (
            "Investigation Flag",
            "Claim description contains fraud-related keywords."
        )

    # Rule 2
    if claim_type == "injury":
        return (
            "Specialist Queue",
            "Claim type is injury."
        )

    # Rule 3
    if missing_fields:
        return (
            "Manual Review",
            "Mandatory fields are missing."
        )

    # Rule 4
    if estimated_damage < 25000:
        return (
            "Fast-track",
            "Estimated damage is below ₹25,000."
        )

    # Default
    return (
        "Standard Processing",
        "Claim requires standard processing."
    )
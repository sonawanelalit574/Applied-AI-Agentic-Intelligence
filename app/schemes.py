"""
Demo rule catalogue. These simplified rules are for product demonstration only.
Replace/validate every criterion, benefit, and URL against current official guidance
before any real-world use. Unknown facts are never treated as true.
"""
SCHEMES = [
    {
        "id": "jdy", "name": "PM Jan Dhan Yojana",
        "benefit": "Access to a basic bank account and eligible banking services",
        "description": "Basic financial inclusion and banking access.",
        "url": "https://pmjdy.gov.in/",
        "documents": ["Aadhaar or other accepted identity document", "Address details", "Photograph (if required)"],
        "criteria": [{"field": "bank_account", "op": "eq", "value": False, "label": "Does not currently have a bank account"}],
        "note": "Illustrative match only; confirm account-opening requirements with a participating bank."
    },
    {
        "id": "pmkisan", "name": "PM-KISAN",
        "benefit": "Eligible farmer families may receive ₹6,000 per year in instalments",
        "description": "Income support scheme for eligible landholding farmer families.",
        "url": "https://pmkisan.gov.in/",
        "documents": ["Aadhaar", "Land records", "Bank account details"],
        "criteria": [{"field": "farmer", "op": "eq", "value": True, "label": "Identifies as a farmer"}],
        "note": "Landholding, exclusion categories, e-KYC and other official conditions must be checked."
    },
    {
        "id": "pmjay", "name": "Ayushman Bharat PM-JAY",
        "benefit": "Eligible families receive health cover under PM-JAY",
        "description": "Cashless hospitalisation cover for eligible beneficiaries.",
        "url": "https://pmjay.gov.in/",
        "documents": ["Accepted beneficiary identification", "Ration/family details if requested"],
        "criteria": [{"field": "bpl", "op": "eq", "value": True, "label": "Reports BPL status"}],
        "note": "BPL status alone does not establish PM-JAY eligibility. Verify beneficiary status on the official portal."
    },
    {
        "id": "ujjwala", "name": "Pradhan Mantri Ujjwala Yojana",
        "benefit": "LPG connection support for eligible adult women in qualifying households",
        "description": "Clean cooking fuel access.",
        "url": "https://www.pmuy.gov.in/",
        "documents": ["Applicant identity/address proof", "Ration or household composition document", "Bank details"],
        "criteria": [
            {"field": "gender", "op": "eq", "value": "woman", "label": "Applicant is a woman"},
            {"field": "lpg_connection", "op": "eq", "value": False, "label": "Does not already have an LPG connection"}
        ],
        "note": "Current eligibility categories and application rules must be checked with an authorized distributor."
    },
    {
        "id": "awas", "name": "PMAY-Gramin",
        "benefit": "Housing assistance may be available to selected eligible rural households",
        "description": "Support for eligible rural households to obtain a pucca house.",
        "url": "https://pmayg.nic.in/",
        "documents": ["Household details", "Aadhaar where required", "Bank account details", "Relevant local records"],
        "criteria": [
            {"field": "rural", "op": "eq", "value": True, "label": "Lives in a rural area"},
            {"field": "pucca_house", "op": "eq", "value": False, "label": "Does not have a pucca house"}
        ],
        "note": "Selection is governed by official deprivation/verification processes; these two answers are not sufficient."
    },
    {
        "id": "apy", "name": "Atal Pension Yojana",
        "benefit": "Pension product with contribution based on age and chosen pension amount",
        "description": "Pension scheme accessed through participating banks.",
        "url": "https://www.npscra.nsdl.co.in/",
        "documents": ["Savings bank account", "Identity details", "Mobile number"],
        "criteria": [
            {"field": "age", "op": "range", "min": 18, "max": 40, "label": "Age is between 18 and 40"},
            {"field": "bank_account", "op": "eq", "value": True, "label": "Has a bank account"}
        ],
        "note": "Current tax-payer restrictions and other rules must be checked before enrolment."
    },
    {
        "id": "sukanya", "name": "Sukanya Samriddhi Account",
        "benefit": "Long-term savings account for an eligible girl child",
        "description": "Savings scheme for the future of a girl child.",
        "url": "https://www.indiapost.gov.in/",
        "documents": ["Girl child's birth certificate", "Guardian identity/address proof"],
        "criteria": [{"field": "girl_child_under_10", "op": "eq", "value": True, "label": "Has a girl child under 10"}],
        "note": "Account opening limits and detailed rules apply; check India Post or an authorized bank."
    },
    {
        "id": "matru", "name": "Pradhan Mantri Matru Vandana Yojana",
        "benefit": "Maternity benefit subject to current scheme conditions",
        "description": "Support for eligible pregnant and lactating women.",
        "url": "https://pmmvy.wcd.gov.in/",
        "documents": ["MCP/RCHI card", "Identity details", "Bank account details"],
        "criteria": [
            {"field": "gender", "op": "eq", "value": "woman", "label": "Applicant is a woman"},
            {"field": "pregnant_or_nursing", "op": "eq", "value": True, "label": "Pregnant or nursing"}
        ],
        "note": "Benefit amount, parity and eligibility rules vary under current guidelines; verify with local authorities."
    },
    {
        "id": "nsap", "name": "National Social Assistance Programme",
        "benefit": "Pension assistance may be available to eligible older persons and other groups",
        "description": "Social assistance for eligible vulnerable households.",
        "url": "https://nsap.nic.in/",
        "documents": ["Age proof", "Income/BPL or other eligibility evidence", "Bank account details"],
        "criteria": [
            {"field": "age", "op": "min", "value": 60, "label": "Age is 60 or above"},
            {"field": "bpl", "op": "eq", "value": True, "label": "Reports BPL status"}
        ],
        "note": "State-level rules and pension amounts differ. Confirm with the relevant state authority."
    }
]

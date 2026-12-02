CWE_MAPPING = {
    "B301": {
        "cwe": "CWE-502",
        "name": "Deserialization of Untrusted Data"
    },
    "B302": {
        "cwe": "CWE-502",
        "name": "Unsafe Deserialization"
    },
    "B307": {
        "cwe": "CWE-95",
        "name": "Dynamic Code Evaluation"
    },
    "B607": {
        "cwe": "CWE-426",
        "name": "Untrusted Search Path"
    }
}


def get_cwe_mapping(test_id):
    return CWE_MAPPING.get(
        test_id,
        {
            "cwe": "Not Mapped",
            "name": "Manual Review Required"
        }
    )
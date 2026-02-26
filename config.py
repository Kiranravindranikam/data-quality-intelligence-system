# ---------------------------
# Rule-Based Validation Rules
# ---------------------------
RULES = {
    "Age": {"min": 0, "max": 100},
    "Salary": {"min": 0}
}

# ---------------------------
# Quality Score Weights
# ---------------------------
QUALITY_SCORE_WEIGHTS = {
    "missing": 0.4,
    "duplicates": 0.2,
    "outliers": 0.2,
    "rules": 0.2
}
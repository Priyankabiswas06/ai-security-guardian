# ai/model.py

SEVERITY_MAP = {
    "Open Security Group": "HIGH",
    "Public S3 Bucket": "CRITICAL",
    "Unused IAM User": "MEDIUM"
}

def train_model():
    # No training needed for rule-based AI
    return True

def predict_severity(issue):
    return SEVERITY_MAP.get(issue, "LOW")

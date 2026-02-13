from scanner.aws_scanner import scan_security_groups
from ai.model import train_model, predict_severity
import pandas as pd

print("\n🔐 AI Security Guardian Started\n")

# Train AI model
print("📊 Training AI model...")
train_model()
print("✅ AI model trained\n")

# Scan AWS
print("🔍 Scanning AWS Security Groups...")
findings = scan_security_groups()

print(f"📌 Raw findings count: {len(findings)}")

if not findings:
    print("⚠️ No insecure security groups found.")
else:
    results = []
    for f in findings:
        ai_severity = predict_severity(f["issue"])
        f["ai_severity"] = ai_severity
        results.append(f)

    df = pd.DataFrame(results)

    print("\n🚨 INSECURE SECURITY GROUPS FOUND:\n")
    print(df)

    df.to_csv("data/findings.csv", index=False)
    print("\n📁 Report saved to data/findings.csv")

print("\n🏁 Scan finished.\n")

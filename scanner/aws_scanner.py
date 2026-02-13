import boto3
from scanner.rules import check_open_security_group

def scan_security_groups():
    ec2 = boto3.client("ec2")
    response = ec2.describe_security_groups()

    findings = []

    for sg in response["SecurityGroups"]:
        if check_open_security_group(sg):
            findings.append({
                "resource": sg["GroupId"],
                "issue": "Open Security Group",
                "severity": "HIGH"
            })

    return findings

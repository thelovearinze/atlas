import boto3


ec2 = boto3.client("ec2", region_name="us-east-1")


def find_open_security_groups():

    findings = []

    security_groups = ec2.describe_security_groups()["SecurityGroups"]

    for sg in security_groups:

        for permission in sg.get("IpPermissions", []):

            for ip_range in permission.get("IpRanges", []):

                if ip_range.get("CidrIp") == "0.0.0.0/0":

                    findings.append({
                        "security_group": sg["GroupId"],
                        "name": sg["GroupName"],
                        "port": permission.get("FromPort"),
                        "risk": "OPEN_TO_WORLD"
                    })

    return findings


risks = find_open_security_groups()

print("\n=== SECURITY RISKS DETECTED ===\n")

if not risks:

    print("No critical risks detected.")

else:

    for risk in risks:

        print(
            f"""
Security Group: {risk['security_group']}
Name: {risk['name']}
Port: {risk['port']}
Risk: {risk['risk']}
"""
        )
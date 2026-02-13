def check_open_security_group(sg):
    for permission in sg.get("IpPermissions", []):
        for ip_range in permission.get("IpRanges", []):
            if ip_range.get("CidrIp") == "0.0.0.0/0":
                return True
    return False

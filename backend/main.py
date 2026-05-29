import boto3
import json

from graph import graph
from graph import add_node
from graph import add_relationship


ec2 = boto3.client(
    "ec2",
    region_name="us-east-1"
)


vpcs = ec2.describe_vpcs()["Vpcs"]

subnets = ec2.describe_subnets()["Subnets"]

route_tables = ec2.describe_route_tables()["RouteTables"]

internet_gateways = ec2.describe_internet_gateways()["InternetGateways"]

security_groups = ec2.describe_security_groups()["SecurityGroups"]

instances = ec2.describe_instances()["Reservations"]


def is_security_group_public(security_group):

    for permission in security_group.get("IpPermissions", []):

        for ip_range in permission.get("IpRanges", []):

            if ip_range.get("CidrIp") == "0.0.0.0/0":

                return True

    return False


for vpc in vpcs:

    add_node(
        vpc["VpcId"],
        "VPC",
        level=1
    )

    # INTERNET GATEWAYS

    for igw in internet_gateways:

        for attachment in igw["Attachments"]:

            if attachment["VpcId"] == vpc["VpcId"]:

                add_node(
                    igw["InternetGatewayId"],
                    "InternetGateway",
                    level=2
                )

                add_relationship(
                    vpc["VpcId"],
                    igw["InternetGatewayId"],
                    "ATTACHED_TO_IGW"
                )

    # ROUTE TABLES

    for route_table in route_tables:

        if route_table["VpcId"] == vpc["VpcId"]:

            add_node(
                route_table["RouteTableId"],
                "RouteTable",
                level=2
            )

            add_relationship(
                vpc["VpcId"],
                route_table["RouteTableId"],
                "HAS_ROUTE_TABLE"
            )

    # SUBNETS

    for subnet in subnets:

        if subnet["VpcId"] == vpc["VpcId"]:

            add_node(
                subnet["SubnetId"],
                "Subnet",
                level=3
            )

            add_relationship(
                vpc["VpcId"],
                subnet["SubnetId"],
                "HAS_SUBNET"
            )

    # SECURITY GROUPS

    for sg in security_groups:

        if sg["VpcId"] == vpc["VpcId"]:

            sg_name = sg.get(
                "GroupName",
                "SecurityGroup"
            )

            is_public = is_security_group_public(sg)

            risk_level = (
                "HIGH_RISK"
                if is_public
                else "SECURE"
            )

            add_node(
                sg["GroupId"],
                "SecurityGroup",
                level=2,
                risk=risk_level
            )

            add_relationship(
                vpc["VpcId"],
                sg["GroupId"],
                "HAS_SECURITY_GROUP"
            )

            if is_public:

                print(
                    f"""
WARNING DETECTED

Security Group:
{sg_name}

Security Group ID:
{sg["GroupId"]}

Risk:
Public inbound access detected
"""
                )

    # EC2 INSTANCES

    for reservation in instances:

        for instance in reservation["Instances"]:

            if instance["VpcId"] == vpc["VpcId"]:

                instance_id = instance["InstanceId"]

                add_node(
                    instance_id,
                    "EC2Instance",
                    level=4
                )

                add_relationship(
                    vpc["VpcId"],
                    instance_id,
                    "HOSTS_INSTANCE"
                )

                # INSTANCE -> SUBNET

                subnet_id = instance.get("SubnetId")

                if subnet_id:

                    add_relationship(
                        subnet_id,
                        instance_id,
                        "CONTAINS_INSTANCE"
                    )

                # INSTANCE -> SECURITY GROUP

                for sg in instance.get("SecurityGroups", []):

                    add_relationship(
                        instance_id,
                        sg["GroupId"],
                        "USES_SECURITY_GROUP"
                    )


with open("backend/data.json", "w") as file:

    json.dump(graph, file, indent=2)


print("Graph exported successfully.")
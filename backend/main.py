import boto3

from graph import graph
from graph import add_node
from graph import add_relationship

ec2 = boto3.client("ec2", region_name="us-east-1")

vpcs = ec2.describe_vpcs()["Vpcs"]
subnets = ec2.describe_subnets()["Subnets"]
route_tables = ec2.describe_route_tables()["RouteTables"]
internet_gateways = ec2.describe_internet_gateways()["InternetGateways"]

for vpc in vpcs:

    add_node(vpc["VpcId"], "VPC")
    for igw in internet_gateways:

        for attachment in igw["Attachments"]:

            if attachment["VpcId"] == vpc["VpcId"]:

                add_node(
                    igw["InternetGatewayId"],
                    "InternetGateway"
                )

                add_relationship(
                    vpc["VpcId"],
                    igw["InternetGatewayId"],
                    "ATTACHED_TO_IGW"
                )
    for route_table in route_tables:

        if route_table["VpcId"] == vpc["VpcId"]:

            add_node(
                route_table["RouteTableId"],
                "RouteTable"
            )

            add_relationship(
                vpc["VpcId"],
                route_table["RouteTableId"],
                "HAS_ROUTE_TABLE"
            )

    for subnet in subnets:

        if subnet["VpcId"] == vpc["VpcId"]:

            add_node(subnet["SubnetId"], "Subnet")

            add_relationship(
                vpc["VpcId"],
                subnet["SubnetId"],
                "HAS_SUBNET"
            )
            for association in route_table.get("Associations", []):

                if association.get("SubnetId") == subnet["SubnetId"]:

                    add_relationship(
                        subnet["SubnetId"],
                        route_table["RouteTableId"],
                        "USES_ROUTE_TABLE"
                    )

for relationship in graph["relationships"]:
    print(relationship)
# Atlas Graph Model

## Core Principle

Atlas models AWS infrastructure as connected graph relationships.

Every resource is:

- a node
- connected by relationships
- queryable through dependency traversal

---

## Initial Node Types

### VPC
Represents an AWS VPC.

### Subnet
Represents a subnet inside a VPC.

### RouteTable
Represents a VPC route table.

### InternetGateway
Represents an IGW attached to a VPC.

### NatGateway
Represents a NAT Gateway.

### SecurityGroup
Represents a Security Group.

### TransitGateway
Represents an AWS Transit Gateway.

### TGWAttachment
Represents a TGW VPC attachment.

---

## Initial Relationships

(VPC)-[:HAS_SUBNET]->(Subnet)

(VPC)-[:HAS_ROUTE_TABLE]->(RouteTable)

(VPC)-[:ATTACHED_TO]->(InternetGateway)

(VPC)-[:USES_NAT]->(NatGateway)

(VPC)-[:CONNECTED_TO]->(TransitGateway)

(Subnet)-[:USES_ROUTE_TABLE]->(RouteTable)

(RouteTable)-[:ROUTES_TO]->(InternetGateway)

(RouteTable)-[:ROUTES_TO]->(NatGateway)

(RouteTable)-[:ROUTES_TO]->(TransitGateway)

(SecurityGroup)-[:ASSOCIATED_WITH]->(VPC)

(TGWAttachment)-[:CONNECTS]->(VPC)

(TGWAttachment)-[:CONNECTS]->(TransitGateway)

---

## Example Questions

- Which VPCs depend on this NAT Gateway?
- Which routes become invalid if a TGW fails?
- Which subnets lose internet connectivity?
- Which VPCs become isolated if an attachment is removed?
- Which resources are single points of failure?

---

## Design Goal

Atlas should reason about infrastructure relationships, not just display infrastructure resources.
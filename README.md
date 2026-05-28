# Atlas

Atlas is an infrastructure intelligence platform that models AWS network topology as a graph to analyze connectivity, predict blast radius, and simulate infrastructure failures before deployment.

## MVP Scope

Atlas v0.1 supports:

- VPCs
- Subnets
- Route Tables
- Internet Gateways
- NAT Gateways
- Security Groups
- Transit Gateway
- Transit Gateway Attachments

## Core Features

- Infrastructure graph modeling
- Dependency mapping
- Reachability analysis
- Blast radius simulation
- Failure impact analysis

## Example Questions Atlas Should Answer

- What breaks if this NAT Gateway fails?
- Which VPCs lose connectivity if a TGW attachment is removed?
- Which workloads bypass inspection?
- Which routes create unintended internet exposure?
- Which resources are critical dependency points?

## Architecture Direction

Atlas will:

1. Collect AWS infrastructure metadata
2. Build a graph representation of relationships
3. Analyze dependencies and connectivity
4. Simulate infrastructure failures
5. Visualize topology and impact paths

## Initial Tech Stack

- Python
- Neo4j
- Boto3
- FastAPI
- React
- Cytoscape.js
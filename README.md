# Atlas

Real-time AWS Infrastructure Graph and Cloud Security Posture Management Platform.

Atlas discovers AWS infrastructure resources, maps relationships between cloud assets, identifies security risks, and visualizes cloud environments through an interactive infrastructure graph.

## Dashboard Preview

![Atlas Dashboard](docs/atlas-dashboard.jpeg)

---

## Quick Start

Clone the repository:

```bash
git clone https://github.com/thelovearinze/atlas.git
cd atlas
```

Run infrastructure discovery:

```bash
python3 backend/main.py
```

Run risk analysis:

```bash
python3 backend/risk_engine.py
```

Start the frontend dashboard:

```bash
python3 -m http.server 8000
```

Open:

```text
http://localhost:8000/frontend/index.html
```

---

## Features

### Infrastructure Discovery

Atlas automatically discovers:

* VPCs
* Subnets
* Route Tables
* Internet Gateways
* Security Groups
* EC2 Instances

---

### Infrastructure Relationship Mapping

Atlas builds infrastructure relationships including:

* VPC → Subnet
* VPC → Route Table
* VPC → Security Group
* VPC → Internet Gateway
* Subnet → EC2 Instance

---

### Security Risk Detection

Atlas identifies cloud security risks such as:

* Security Groups open to the internet
* Public inbound access exposure
* High-risk cloud resources

Risky resources are automatically highlighted inside the infrastructure graph.

---

### Terraform Awareness

Atlas parses Terraform configurations and extracts infrastructure resources for visibility and future drift detection capabilities.

---

### Dashboard Metrics

Atlas provides:

* Total VPC count
* Total subnet count
* Total EC2 count
* Total security group count
* Total security risk count